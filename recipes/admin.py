from django.contrib import admin
from .models import Recipe, RecipeIngredient


class RecipeIngredientInline(admin.TabularInline):
    """
    Inline admin for RecipeIngredient to manage ingredients within the Recipe admin.
    """

    model = RecipeIngredient
    extra = 1  # Number of empty forms to display
    verbose_name = "Ingredient"
    verbose_name_plural = "Ingredients"


# ModelAdmin: Customizes the admin interface for a specific model.
class RecipeAdmin(admin.ModelAdmin):
    """
    Custom admin for the Recipe model.
    """

    list_display = (
        "name",
        "description",
        "category",
        "pk",
    )  # Specifies what fields to display in the list view.
    inlines = [RecipeIngredientInline]  # Add the inline to manage ingredients

    def get_form(self, request, obj=None, **kwargs):
        """
        Overrides the get_form method to store the current object (Recipe) in the request.
        This is used for potential future customizations.
        """
        setattr(request, "_obj_", obj)
        return super().get_form(request, obj, **kwargs)


# Register models with their respective admin classes.
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(RecipeIngredient)  # Register the intermediary model



# References:
# - Django Admin Documentation: https://docs.djangoproject.com/en/stable/ref/contrib/admin/
# - ModelAdmin: https://docs.djangoproject.com/en/stable/ref/contrib/admin/#modeladmin-objects
# - InlineModelAdmin: https://docs.djangoproject.com/en/stable/ref/contrib/admin/#inlinemodeladmin-objects
# - TabularInline: https://docs.djangoproject.com/en/stable/ref/contrib/admin/#tabularinline
# - formfield_for_foreignkey: https://docs.djangoproject.com/en/stable/ref/contrib/admin/#django.contrib.admin.ModelAdmin.formfield_for_foreignkey
# - get_formset : https://docs.djangoproject.com/en/stable/ref/contrib/admin/#django.contrib.admin.InlineModelAdmin.get_formset
