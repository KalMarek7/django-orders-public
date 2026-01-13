from django import forms
from .models import Order, OrderItem, OrderImage
from ingredients.models import Ingredient


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            "name",
            "recipe",
            "status",
            "deadline",
            "description",
            "price",
            "categories",
        ]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors"
                }
            ),
            "recipe": forms.Select(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors"
                }
            ),
            "status": forms.Select(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors"
                }
            ),
            "deadline": forms.DateTimeInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                    "type": "datetime-local",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "w-full h-40 px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors",
                }
            ),
            "price": forms.NumberInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                    "placeholder": "Price",
                }
            ),
            "categories": forms.CheckboxSelectMultiple(
                attrs={
                    "class": "px-4 py-3 mr-1 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors"
                }
            ),
        }


class OrderImageForm(forms.ModelForm):
    class Meta:
        model = OrderImage
        fields = ["image"]
        widgets = {
            "image": forms.FileInput(
                attrs={
                    "class": "w-full px-3 py-2 mr-1 mt-4 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#670D2F] dark:text-white transition-colors"
                }
            )
        }


class OrderItemForm(forms.ModelForm):
    ingredient = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                "placeholder": "Ingredient Name",
            }
        )
    )

    class Meta:
        model = OrderItem
        fields = ["quantity", "unit", "price"]
        widgets = {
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
            "price": forms.NumberInput(
                attrs={
                    "class": "w-full px-4 py-3 rounded-lg border border-gray-300 dark:border-[#7A1538] focus:outline-none focus:ring-2 focus:ring-[#670D2F] focus:border-transparent dark:bg-[#7A1538] dark:text-white transition-colors",
                    "placeholder": "Price",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if (
            self.instance
            and self.instance.pk
            and hasattr(self.instance, "ingredient")
            and self.instance.ingredient
        ):
            self.fields["ingredient"].initial = self.instance.ingredient.name

    def save(self, commit=True):
        ingredient_name = self.cleaned_data.get("ingredient")
        if ingredient_name:
            print(ingredient_name)
            ingredient, _ = Ingredient.objects.get_or_create(
                name=ingredient_name.strip()
            )
            self.instance.ingredient = ingredient
        return super().save(commit)


OrderItemFormSet = forms.inlineformset_factory(
    Order, OrderItem, form=OrderItemForm, extra=1, can_delete=True
)
OrderImageFormSet = forms.inlineformset_factory(
    Order, OrderImage, form=OrderImageForm, extra=1, can_delete=True
)
