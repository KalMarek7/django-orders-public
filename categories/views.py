from django.views import generic
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Category


class CategoryListView(LoginRequiredMixin, generic.ListView):
    model = Category
    template_name = "categories/category_list.html"
    context_object_name = "categories"
    paginate_by = 10


class CategoryCreateView(LoginRequiredMixin, generic.CreateView):
    model = Category
    template_name = "categories/category_form.html"
    fields = ["name"]
    success_url = reverse_lazy("categories:list")


class CategoryUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Category
    template_name = "categories/category_form.html"
    fields = ["name"]
    success_url = reverse_lazy("categories:list")


class CategoryDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Category
    template_name = "categories/category_confirm_delete.html"
    success_url = reverse_lazy("categories:list")
