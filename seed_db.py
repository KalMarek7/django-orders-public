import os

import django
from django.core.files import File

# 1. Set up Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "recipies_app.settings")
django.setup()

# 2. Import your models AFTER django.setup()
from categories.models import Category  # noqa: E402
from ingredients.models import Ingredient  # noqa: E402
from orders.models import Order, OrderImage, OrderItem  # noqa: E402
from recipes.models import Recipe  # noqa: E402


def run_seed():
    print("Seeding database...")

    # Clean up existing data
    OrderItem.objects.all().delete()
    OrderImage.objects.all().delete()
    Order.objects.all().delete()
    Ingredient.objects.filter(name__in=["Flour", "Sugar", "Eggs"]).delete()
    Recipe.objects.filter(name="Cake Starter").delete()
    Category.objects.filter(name="Cake").delete()
    print("Existing data cleared.")

    # Create Category
    category, created = Category.objects.get_or_create(name="Cake")
    print(f"{'Created' if created else 'Skipped'}: Category '{category.name}'")

    # Create Recipe
    recipe, created = Recipe.objects.get_or_create(
        name="Cake Starter",
        description="Recipe used to create a cake order.",
        category=category,
    )
    print(f"{'Created' if created else 'Skipped'}: Recipe '{recipe.name}'")

    # Create Ingredients
    ingredient1, created = Ingredient.objects.get_or_create(name="Flour")
    print(f"{'Created' if created else 'Skipped'}: Ingredient '{ingredient1.name}'")
    ingredient2, created = Ingredient.objects.get_or_create(name="Sugar")
    print(f"{'Created' if created else 'Skipped'}: Ingredient '{ingredient2.name}'")
    ingredient3, created = Ingredient.objects.get_or_create(name="Eggs")
    print(f"{'Created' if created else 'Skipped'}: Ingredient '{ingredient3.name}'")

    # Create Order
    order, created = Order.objects.get_or_create(
        name="Birthday Cake Order",
        recipe=recipe,
        description="A special birthday cake for a client.",
        price=50.00,
        total_cost=10.50,
    )
    if created:
        order.categories.add(category)
        print(f"Created: Order '{order.name}'")
    else:
        print(f"Skipped: Order '{order.name}' already exists")

    # Create OrderItems (linking ingredients to the order)
    order_item1, created = OrderItem.objects.get_or_create(
        order=order,
        ingredient=ingredient1,
        quantity=500,
        unit="g",
        price=5.00,
    )
    print(f"{'Created' if created else 'Skipped'}: OrderItem for '{ingredient1.name}'")
    order_item2, created = OrderItem.objects.get_or_create(
        order=order,
        ingredient=ingredient2,
        quantity=250,
        unit="g",
        price=3.00,
    )
    print(f"{'Created' if created else 'Skipped'}: OrderItem for '{ingredient2.name}'")
    order_item3, created = OrderItem.objects.get_or_create(
        order=order,
        ingredient=ingredient3,
        quantity=6,
        unit="units",
        price=2.50,
    )
    print(f"{'Created' if created else 'Skipped'}: OrderItem for '{ingredient3.name}'")

    # Create OrderImage
    image_path = "media/order_images/10000039077.jpg"
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            django_file = File(f)
            order_image, created = OrderImage.objects.get_or_create(order=order)
            if created:
                order_image.image.save(
                    os.path.basename(image_path), django_file, save=True
                )
                print("Created: OrderImage and linked to placeholder.jpg")
            else:
                print("Skipped: OrderImage already exists.")
    else:
        print(
            f"Warning: Placeholder image not found at {image_path}. Skipping image creation."
        )

    print("Seeding completed.")


if __name__ == "__main__":
    run_seed()
