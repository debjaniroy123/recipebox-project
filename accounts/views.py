from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils import timezone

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
            # commit=False makes the user object but doesn't save it yet,
            # so I can change something first
            user = form.save(commit=False)
            # the account can't log in until the email link is clicked
            user.is_active = False
            # now save it (the password is stored hashed, not as plain text)
            user.save()

            send_activation_email(request, user)
            return render(request, "accounts/check_email.html", {"email": user.email})
    else:
        form = SignupForm()

    return render(request, "accounts/signup.html", {"form": form})


def send_activation_email(request, user):
    # uid is the user's id number, changed into text that is safe to put in an address
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    # the token is a long code that only works for this user
    token = default_token_generator.make_token(user)

    # the full link, with http://127.0.0.1:8000 at the front
    path = reverse("accounts:activate", args=[uid, token])
    link = request.build_absolute_uri(path)

    subject = "Activate your Recipe Box account"
    message = (
        "Hello " + user.username + ",\n\n"
        + "Thank you for signing up. Click this link to activate your account:\n\n"
        + link + "\n\n"
        + "If you didn't sign up, you can ignore this email.\n"
    )
    # None means "use DEFAULT_FROM_EMAIL from settings.py"
    send_mail(subject, message, None, [user.email])


def activate(request, uidb64, token):
    # turn the uid back into a number and find the user.
    # if someone changed the link by hand this can fail, so I catch the errors
    try:
        user_id = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=user_id)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, "Your account is active now. You can log in.")
        return redirect("accounts:login")

    # wrong or old link
    return render(request, "accounts/activation_invalid.html")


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
            favorite = Favorite.objects.create(user=request.user, recipe=recipe)
            messages.success(request, recipe.title + " was saved to your favourites.")
            send_favorite_email(favorite)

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


def send_favorite_email(favorite):
    # a small notification email after saving a recipe
    user = favorite.user
    if user.email == "":
        return

    recipe = favorite.recipe
    subject = "You saved " + recipe.title
    message = (
        "Hello " + user.username + ",\n\n"
        + "You saved this recipe in Recipe Box:\n\n"
        + recipe.title + " by " + recipe.cook + "\n"
        + "Time: " + str(recipe.prep_minutes) + " minutes\n"
        # localtime changes the saved time (UTC) into Dhaka time
        + "Saved on: " + timezone.localtime(favorite.saved_on).strftime("%d %B %Y, %I:%M %p") + "\n\n"
        + "You can find it any time under My favourites. Happy cooking!\n"
    )
    send_mail(subject, message, None, [user.email])
