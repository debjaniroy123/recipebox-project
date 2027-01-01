from django.urls import path
from django.contrib.auth import views as auth_views

from . import views
from .forms import LoginForm

app_name = "accounts"

urlpatterns = [
    # Django already has views for logging in and out, I only give them my template and form
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="accounts/login.html", authentication_form=LoginForm),
        name="login",
    ),
    # LogoutView only works with POST (a form with a button), not with a normal link
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("signup/", views.signup, name="signup"),
    # the link from the activation email
    path("activate/<uidb64>/<token>/", views.activate, name="activate"),
    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("favorites/", views.favorites, name="favorites"),
    path("save/<int:recipe_id>/", views.save_recipe, name="save_recipe"),
    path("remove/<int:recipe_id>/", views.remove_recipe, name="remove_recipe"),
]
