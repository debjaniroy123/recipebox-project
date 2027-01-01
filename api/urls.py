from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views

app_name = "api"

urlpatterns = [
    # class based views need .as_view(), the same as in the recipes app
    path("recipes/", views.RecipeList.as_view(), name="recipe_list"),
    path("recipes/<int:pk>/", views.RecipeDetail.as_view(), name="recipe_detail"),
    path("categories/", views.CategoryList.as_view(), name="category_list"),
    path("categories/<int:pk>/", views.CategoryDetail.as_view(), name="category_detail"),
    # send a username and password here (POST) and get back a token
    path("token/", obtain_auth_token, name="token"),
]
