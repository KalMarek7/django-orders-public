from .models import Recipe, RecipeIngredient
from django.forms import ModelForm
from django import forms


class RecipeForm(ModelForm):
    class Meta:
        model = Recipe
        exclude = ["ingredients"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "w-full h-40 px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors",
                }
            ),
            "category": forms.Select(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors"
                }
            ),
        }


class RecipeIngredientForm(ModelForm):
    class Meta:
        model = RecipeIngredient
        fields = ["ingredient", "quantity", "unit"]
        widgets = {
            "ingredient": forms.Select(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#7A1538] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                }
            ),
            "quantity": forms.NumberInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#7A1538] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                    "placeholder": "Quantity",
                }
            ),
            "unit": forms.TextInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                    "placeholder": "Unit",
                }
            ),
        }
