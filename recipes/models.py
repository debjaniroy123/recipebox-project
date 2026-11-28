from django.db import models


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

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title + " by " + self.cook
