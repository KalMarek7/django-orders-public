import json

from django.conf import settings
from google import genai
from google.api_core import exceptions
from google.genai import types
from pydantic import BaseModel, ValidationError

from ingredients.models import Ingredient


# Pydantic model for item validation
class Item(BaseModel):
    name: str
    quantity: int
    unit: str
    unit_price: float
    total_price: float


# System instruction for gemma model
SYSTEM_INSTRUCTION = """You are a receipt scanner. Your task is to extract the items from a receipt image and return them as a list of dictionaries. SZT means unit.

Pydantic model for item validation:
class Item(BaseModel):
    name: str
    quantity: int | float
    unit: str
    unit_price: int | float
    total_price: int | float

Task:
Output list[Item] containing all the items from the attached receipt image. Use the unit found on the receipt; if no unit is found, default to "SZT". Return ONLY a raw JSON array. Do not include markdown code blocks (```), preamble, or explanations.
[
"""


def get_items_from_receipt(image_bytes: bytes) -> list[dict]:
    """
    Processes a receipt image using the Gemini API and returns a list of items.

    Args:
        image_bytes: The bytes of the receipt image.

    Returns:
        A list of dictionaries, each representing an item from the receipt.

    Raises:
        ValueError: If the API key is not configured.
        RuntimeError: If there is an error calling the Gemini API.
    """
    api_key = settings.GOOGLE_API_KEY
    if not api_key or api_key == "YOUR_GOOGLE_API_KEY":
        raise ValueError("Google API key is not configured in settings.py")

    client = genai.Client(api_key=api_key)
    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=[
                types.Part.from_text(text=SYSTEM_INSTRUCTION),
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type="image/jpeg",
                ),
            ],
        )
        if response.text:
            print(response.text)
            if response.text.startswith("```json"):
                return json.loads(response.text[7:-3])
            else:
                return json.loads(response.text)
        return []
    except (exceptions.GoogleAPICallError, exceptions.RetryError) as e:
        raise RuntimeError(f"Error calling Gemini API: {e}") from e
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Error decoding JSON response from Gemini API: {e}") from e


def process_receipt_items(extracted_items: list[dict]) -> list[dict]:
    """
    Matches extracted receipt items to existing ingredients in the database.

    Args:
        extracted_items: A list of item dictionaries from the receipt.

    Returns:
        A list of dictionaries, each containing the matched ingredient's ID and receipt data.
    """
    processed_items = []
    for item_data in extracted_items:
        try:
            item = Item(**item_data)
            ingredient = Ingredient.objects.filter(name__iexact=item.name).first()

            processed_items.append(
                {
                    "ingredient_id": ingredient.pk if ingredient else None,
                    "name": item.name,
                    "quantity": item.quantity,
                    "unit": item.unit,
                    "price": item.total_price,
                }
            )
        except ValidationError as e:
            # Handle items that don't match the pydantic model
            print(f"Skipping item due to validation error: {item_data}. Error: {e}")
            continue

    return processed_items
