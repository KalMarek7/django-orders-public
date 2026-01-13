from django.db import models

class Category(models.Model):
    """Represents a category of recipes (e.g., cakes, pies)."""

    name = models.CharField(max_length=100, unique=True)  # Categories should be unique

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"  # Correct pluralization