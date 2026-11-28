from django.urls import path
from . import views

# the namespace, so links are written like "recipes:recipe_list"
app_name = "recipes"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("recipes/", views.recipe_list, name="recipe_list"),
    # the same view again, but urls.py passes an extra option to it
    path("recipes/new/", views.recipe_list, {"only_new": True}, name="new_recipes"),
    path("recipes/vegetarian/", views.vegetarian_recipes, name="vegetarian_recipes"),
    path("recipes/search/", views.search, name="search"),
    path("recipes/suggest/", views.suggest_recipe, name="suggest_recipe"),
    path("recipes/<int:recipe_id>/", views.recipe_detail, name="recipe_detail"),
    path("recipes/<int:recipe_id>/json/", views.recipe_json, name="recipe_json"),
    path("stats/", views.recipe_stats, name="recipe_stats"),
    path("categories/", views.category_list, name="category_list"),
    path("categories/<int:category_id>/", views.category_detail, name="category_detail"),
    # an old address that now sends people to the recipe list
    path("all-recipes/", views.old_recipe_list, name="old_recipe_list"),
]
