from django.urls import path
from . import views

app_name = "categories"

urlpatterns = [
    path("", views.CategoryListView.as_view(), name="list"),
    path("create/", views.CategoryCreateView.as_view(), name="category-create"),
    path(
        "update/<int:pk>/", views.CategoryUpdateView.as_view(), name="category-update"
    ),
    path(
        "delete/<int:pk>/", views.CategoryDeleteView.as_view(), name="category-delete"
    ),
]
