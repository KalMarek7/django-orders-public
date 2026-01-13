from django.shortcuts import redirect
from django.forms import inlineformset_factory
from django.urls import reverse, reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import generic
from .models import Recipe, RecipeIngredient
from .forms import RecipeForm, RecipeIngredientForm
from django.contrib import messages


# Create your views here.


class RecipeListView(LoginRequiredMixin, generic.ListView):
    model = Recipe
    template_name = "recipes/recipe_list.html"
    context_object_name = "recipes"
    paginate_by = 10


class RecipeCreateView(LoginRequiredMixin, generic.CreateView):
    model = Recipe
    template_name = "recipes/recipe_form.html"
    form_class = RecipeForm

    def get_success_url(self):
        return reverse("recipes:list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        RecipeIngredientFormSet = inlineformset_factory(
            Recipe,
            RecipeIngredient,
            form=RecipeIngredientForm,
            extra=1,
            can_delete=True,
        )
        if self.request.POST:
            context["formset"] = RecipeIngredientFormSet(self.request.POST)
        else:
            context["formset"] = RecipeIngredientFormSet()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context["formset"]
        if form.is_valid() and formset.is_valid():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
            messages.success(self.request, "Recipe created successfully.")
            return redirect(self.get_success_url())
        else:
            return self.render_to_response(self.get_context_data(form=form))


class RecipeDetailView(LoginRequiredMixin, generic.DetailView):
    model = Recipe
    template_name = "recipes/recipe_detail.html"
    context_object_name = "recipe"


class RecipeUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Recipe
    template_name = "recipes/recipe_form.html"
    form_class = RecipeForm

    def get_success_url(self):
        return reverse("recipes:recipe-detail", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        RecipeIngredientFormSet = inlineformset_factory(
            Recipe,
            RecipeIngredient,
            extra=1,
            can_delete=True,
            form=RecipeIngredientForm,
        )
        if self.request.POST:
            context["formset"] = RecipeIngredientFormSet(
                self.request.POST, instance=self.object
            )
        else:
            context["formset"] = RecipeIngredientFormSet(instance=self.object)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context["formset"]
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(self.request, "Recipe updated successfully.")
            return redirect(self.get_success_url())
        else:
            return self.render_to_response(self.get_context_data(form=form))


class RecipeDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Recipe
    success_url = reverse_lazy("recipes:list")

    def form_valid(self, form):
        messages.success(self.request, "Recipe deleted successfully.")
        return super().form_valid(form)
