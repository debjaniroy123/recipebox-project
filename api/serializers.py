from rest_framework import serializers

# the api has no models of its own, it uses the ones from the recipes app
from recipes.models import Recipe, Category


# a serializer is like a ModelForm, but for JSON:
# it turns a Recipe object into JSON for the answer,
# and it checks JSON that is sent in before saving it as a Recipe


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description"]


class RecipeSerializer(serializers.ModelSerializer):
    # category on its own is only the id number (e.g. 1).
    # this extra field also shows the name. It is read only: you can see it, but not send it
    category_name = serializers.ReadOnlyField(source="category.name")

    class Meta:
        model = Recipe
        fields = [
            "id",
            "title",
            "cook",
            "description",
            "ingredients",
            "instructions",
            "published_date",
            "prep_minutes",
            "cost",
            "is_vegetarian",
            "added_on",
            "category",
            "category_name",
        ]
