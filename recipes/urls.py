from django.urls import path
from . import views as recipes_views

app_name = "recipes"

urlpatterns = [
    path("", recipes_views.RecipeListView.as_view(), name="list"),
    path("<int:pk>/", recipes_views.RecipeDetailView.as_view(), name="recipe-detail"),
    path(
        "<int:pk>/update",
        recipes_views.RecipeUpdateView.as_view(),
        name="recipe-update",
    ),
    path("create/", recipes_views.RecipeCreateView.as_view(), name="recipe-create"),
    path(
        "<int:pk>/delete",
        recipes_views.RecipeDeleteView.as_view(),
        name="recipe-delete",
    ),
]
