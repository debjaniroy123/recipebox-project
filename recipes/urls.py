from django.urls import path
from . import views

# the namespace, so links are written like "recipes:recipe_list"
app_name = "recipes"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    # class based views need .as_view()
    path("recipes/", views.RecipeListView.as_view(), name="recipe_list"),
    # the same view again, but urls.py passes an extra option to it
    path("recipes/new/", views.RecipeListView.as_view(), {"only_new": True}, name="new_recipes"),
    path("recipes/add/", views.RecipeCreateView.as_view(), name="recipe_add"),
    path("recipes/vegetarian/", views.vegetarian_recipes, name="vegetarian_recipes"),
    path("recipes/search/", views.search, name="search"),
    path("recipes/suggest/", views.suggest_recipe, name="suggest_recipe"),
    path("recipes/<int:recipe_id>/", views.RecipeDetailView.as_view(), name="recipe_detail"),
    path("recipes/<int:recipe_id>/edit/", views.RecipeUpdateView.as_view(), name="recipe_edit"),
    path("recipes/<int:recipe_id>/delete/", views.RecipeDeleteView.as_view(), name="recipe_delete"),
    path("recipes/<int:recipe_id>/quick-edit/", views.recipe_quick_edit, name="recipe_quick_edit"),
    path("recipes/<int:recipe_id>/json/", views.recipe_json, name="recipe_json"),
    path("stats/", views.recipe_stats, name="recipe_stats"),
    path("contact/", views.contact, name="contact"),
    path("contact/thanks/", views.contact_thanks, name="contact_thanks"),
    path("categories/", views.category_list, name="category_list"),
    path("categories/add/", views.category_add, name="category_add"),
    path("categories/<int:category_id>/", views.category_detail, name="category_detail"),
    path("categories/<int:category_id>/edit/", views.category_edit, name="category_edit"),
    # an old address that now sends people to the recipe list
    path("all-recipes/", views.old_recipe_list, name="old_recipe_list"),
]
