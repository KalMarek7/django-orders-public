from django.shortcuts import render
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin
from ingredients.models import Ingredient
from django.urls import reverse, reverse_lazy
from .forms import IngredientForm
from django.contrib import messages


class Home(LoginRequiredMixin, generic.ListView):
    model = Ingredient
    template_name = "ingredients/ingredient_list.html"
    context_object_name = "ingredients"
    paginate_by = 12

    def get_queryset(self):
        return Ingredient.objects.all().order_by("-id")


class IngredientDetailView(LoginRequiredMixin, generic.DetailView):
    model = Ingredient
    template_name = "ingredients/ingredient.html"
    context_object_name = "ingredient"


class IngredientCreateView(LoginRequiredMixin, generic.CreateView):
    model = Ingredient
    template_name = "ingredients/ingredient_form.html"
    form_class = IngredientForm

    def get_success_url(self):
        return reverse("ingredients:list")


class IngredientUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Ingredient
    template_name = "ingredients/ingredient_form.html"
    form_class = IngredientForm
    context_object_name = "ingredient"

    def get_success_url(self):
        return reverse("ingredients:list")


class IngredientDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Ingredient
    template_name = "ingredients/ingredient_confirm_delete.html"
    success_url = reverse_lazy("ingredients:list")

    def form_valid(self, form):
        messages.success(self.request, "Ingredient deleted successfully.")
        return super().form_valid(form)
