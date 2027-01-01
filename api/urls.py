from django.urls import path

from . import views

app_name = "api"

urlpatterns = [
    # class based views need .as_view(), the same as in the recipes app
    path("recipes/", views.RecipeList.as_view(), name="recipe_list"),
    path("recipes/<int:pk>/", views.RecipeDetail.as_view(), name="recipe_detail"),
    path("categories/", views.CategoryList.as_view(), name="category_list"),
    path("categories/<int:pk>/", views.CategoryDetail.as_view(), name="category_detail"),
]
