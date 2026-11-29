from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from recipes.models import Recipe
from .forms import SignupForm, ProfileForm
from .models import Profile, Favorite


def signup(request):
    # someone who is already logged in doesn't need a new account
    if request.user.is_authenticated:
        return redirect("recipes:home")

    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            # save() makes the new user and stores the password safely (hashed, not as plain text)
            user = form.save()
            # log the new user in straight away
            login(request, user)
            messages.success(request, "Welcome, " + user.username + "! Your account was made.")
            return redirect("recipes:home")
    else:
        form = SignupForm()

    return render(request, "accounts/signup.html", {"form": form})


@login_required
def profile(request):
    # get_or_create gives back the profile, or makes an empty one if this user has none yet.
    # it returns two things: the profile, and True/False for "was it just made"
    user_profile, created = Profile.objects.get_or_create(user=request.user)
    favorite_count = Favorite.objects.filter(user=request.user).count()

    context = {
        "profile": user_profile,
        "favorite_count": favorite_count,
    }
    return render(request, "accounts/profile.html", context)


@login_required
def edit_profile(request):
    user_profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile was saved.")
            return redirect("accounts:profile")
    else:
        form = ProfileForm(instance=user_profile)

    return render(request, "accounts/edit_profile.html", {"form": form})


@login_required
def save_recipe(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)

    # only a POST (the button) saves the recipe, just opening the address does nothing
    if request.method == "POST":
        already_saved = Favorite.objects.filter(user=request.user, recipe=recipe).exists()
        if already_saved:
            messages.error(request, recipe.title + " is already in your favourites.")
        else:
            Favorite.objects.create(user=request.user, recipe=recipe)
            messages.success(request, recipe.title + " was saved to your favourites.")

    return redirect("recipes:recipe_detail", recipe_id=recipe.id)


@login_required
def remove_recipe(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)

    if request.method == "POST":
        # find this user's favourite for this recipe
        favorite = Favorite.objects.filter(user=request.user, recipe=recipe).first()
        if favorite is None:
            messages.error(request, "This recipe is not in your favourites.")
        else:
            favorite.delete()
            messages.success(request, recipe.title + " was removed from your favourites.")

    return redirect("recipes:recipe_detail", recipe_id=recipe.id)


@login_required
def favorites(request):
    # only the favourites of the person who is logged in
    my_favorites = Favorite.objects.filter(user=request.user)
    return render(request, "accounts/favorites.html", {"favorites": my_favorites})
