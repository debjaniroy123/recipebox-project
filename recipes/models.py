from django.db import models
from django.urls import reverse


# a manager is the "objects" part in Recipe.objects.all()
# these two give me extra ready-made lists of recipes

class VegetarianManager(models.Manager):
    # only the recipes without meat or fish
    def get_queryset(self):
        return super().get_queryset().filter(is_vegetarian=True)


class QuickManager(models.Manager):
    # recipes that take 30 minutes or less
    def get_queryset(self):
        return super().get_queryset().filter(prep_minutes__lte=30)


class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        # otherwise the admin would say "Categorys"
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Recipe(models.Model):
    # text fields
    title = models.CharField(max_length=200)
    cook = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    ingredients = models.TextField(help_text="One ingredient on each line.")
    instructions = models.TextField()

    # date and number fields
    published_date = models.DateField()
    prep_minutes = models.PositiveIntegerField("Time in minutes")
    cost = models.DecimalField(max_digits=8, decimal_places=2)

    # true / false field
    is_vegetarian = models.BooleanField(default=False)

    # date and time field, filled in by Django when the recipe is first saved
    added_on = models.DateTimeField(auto_now_add=True)

    # relationship: every recipe belongs to one category, a category can have many recipes
    # related_name lets me write category.recipes.all() to get the recipes of a category
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="recipes")

    # the normal manager has to be written first, so it stays the default one
    objects = models.Manager()
    # my own managers: Recipe.vegetarian.all() and Recipe.quick.all()
    vegetarian = VegetarianManager()
    quick = QuickManager()

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title + " by " + self.cook

    def get_absolute_url(self):
        # the address of this recipe's page
        # CreateView and UpdateView use this to know where to go after saving
        return reverse("recipes:recipe_detail", args=[self.id])


class ContactMessage(models.Model):
    # one message sent from the contact page
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    sent_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        # newest messages first
        ordering = ["-sent_on"]

    def __str__(self):
        return self.subject + " from " + self.name
