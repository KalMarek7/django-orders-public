from django.urls import path
from . import views as ingredient_views


app_name = "ingredients"

urlpatterns = [
    path("", ingredient_views.Home.as_view(), name="list"),
    path(
        "<int:pk>/",
        ingredient_views.IngredientDetailView.as_view(),
        name="ingredient-detail",
    ),
    path(
        "create/",
        ingredient_views.IngredientCreateView.as_view(),
        name="ingredient-create",
    ),
    path(
        "<int:pk>/update/",
        ingredient_views.IngredientUpdateView.as_view(),
        name="ingredient-update",
    ),
    path(
        "<int:pk>/delete/",
        ingredient_views.IngredientDeleteView.as_view(),
        name="ingredient-delete",
    ),
]
