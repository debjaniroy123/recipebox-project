from django.db import models
from django.contrib.auth.models import User

from recipes.models import Recipe


class Profile(models.Model):
    # one-to-one: every user has one profile, and every profile belongs to one user
    # Django's User already has username, email, password, first_name and last_name,
    # so the profile only keeps the extra things
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    bio = models.TextField("About me", blank=True)

    def __str__(self):
        return "Profile of " + self.user.username


class Favorite(models.Model):
    # one row for every recipe a user saves
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorites")
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="favorites")
    saved_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-saved_on"]
        # the same user can't save the same recipe twice
        unique_together = ["user", "recipe"]

    def __str__(self):
        return self.user.username + " saved " + self.recipe.title
