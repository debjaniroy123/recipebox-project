from django.contrib import admin

from .models import Profile, Favorite


class ProfileAdmin(admin.ModelAdmin):
    list_display = ["user", "phone"]
    search_fields = ["user__username", "phone"]


class FavoriteAdmin(admin.ModelAdmin):
    list_display = ["user", "recipe", "saved_on"]
    list_filter = ["saved_on"]
    search_fields = ["user__username", "recipe__title"]


admin.site.register(Profile, ProfileAdmin)
admin.site.register(Favorite, FavoriteAdmin)
