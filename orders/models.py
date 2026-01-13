from django.db import models
from recipes.models import Recipe
from ingredients.models import Ingredient
from categories.models import Category


class Order(models.Model):
    id: int
    ORDER_STATUS_CHOICES = [
        ("NOT_STARTED", "Not Started"),
        ("PENDING", "Pending"),
        ("IN_PROGRESS", "In Progress"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    ]

    name = models.CharField(max_length=100, default="New Order")
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=15, choices=ORDER_STATUS_CHOICES, default="PENDING"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    categories = models.ManyToManyField(Category, related_name="orders")

    def __str__(self):
        return self.name


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} {self.unit} of {self.ingredient.name} for Order #{self.order.id}"


class OrderImage(models.Model):
    order = models.ForeignKey(Order, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="order_images/")

    def __str__(self):
        return f"Image for order #{self.order.id}"
