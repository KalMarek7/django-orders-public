from ingredients.models import Ingredient
from django.forms import ModelForm
from django import forms


class IngredientForm(ModelForm):
    class Meta:
        model = Ingredient
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                    "placeholder": "Name",
                }
            ),
        }
