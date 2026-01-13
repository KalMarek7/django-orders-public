from django.db import models
from categories.models import Category
from ingredients.models import Ingredient


class Recipe(models.Model):
    """Represents a recipe for a baked item (e.g., cake, pie)."""

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    ingredients = models.ManyToManyField(Ingredient, through="RecipeIngredient")
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return self.name


class RecipeIngredient(models.Model):
    """Represents the quantity and unit of an ingredient in a specific recipe."""

    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=1, default=0)
    unit = models.CharField(max_length=50, help_text="n.p, gramy, szklanki, sztuki")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    """ class Meta:
        unique_together = (
            "recipe",
            "ingredient",
        )  # Ensure an ingredient appears only once per recipe """

    def __str__(self):
        return f"{self.ingredient.name} ({self.quantity} {self.unit})"
