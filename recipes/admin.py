from django.contrib import admin

from .models import Category, Recipe, ContactMessage


class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]
    search_fields = ["name"]


class RecipeAdmin(admin.ModelAdmin):
    # the columns shown in the list of recipes
    list_display = ["title", "cook", "category", "cost", "is_vegetarian", "published_date"]
    # the filter box on the right side
    list_filter = ["category", "is_vegetarian", "published_date"]
    # the search box at the top
    search_fields = ["title", "cook", "ingredients"]


class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ["subject", "name", "email", "sent_on"]
    search_fields = ["name", "email", "message"]


admin.site.register(Category, CategoryAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(ContactMessage, ContactMessageAdmin)
