from django.urls import path

from . import views

app_name = "api"

urlpatterns = [
    path("recipes/", views.recipe_list, name="recipe_list"),
    path("recipes/<int:recipe_id>/", views.recipe_detail, name="recipe_detail"),
]
