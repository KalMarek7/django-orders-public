import json
from pydantic import BaseModel, ValidationError
from google.api_core import exceptions
from google import genai
from google.genai import types
from django.conf import settings

from ingredients.models import Ingredient

# Pydantic model for item validation
class Item(BaseModel):
    name: str
    quantity: int | float
    unit: str
    unit_price: int | float
    total_price: int | float

# System instruction for the Gemini model
SYSTEM_INSTRUCTION = """
Output a list of all the items from the attached receipt image.
Follow the response_schema.
If the item occurs multiple times, add the quantity to the total_price and have just one entry for that item.
If you can't determine the unit, use 'SZT'.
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

    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        response_mime_type="application/json",
        response_schema=list[Item],
    )

    client = genai.Client(api_key=api_key)

    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=[
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type="image/jpeg",
                ),
            ],
            config=config,
        )
        if response.text:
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