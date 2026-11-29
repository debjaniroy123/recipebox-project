from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages

from .forms import SignupForm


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
