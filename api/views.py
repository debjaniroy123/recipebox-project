from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from recipes.models import Recipe
from .serializers import RecipeSerializer


# @api_view turns a normal function view into an API view.
# the list says which HTTP methods it accepts, anything else gets "405 Method Not Allowed"

@api_view(["GET", "POST"])
def recipe_list(request):
    if request.method == "GET":
        recipes = Recipe.objects.all()
        # many=True because it's a list of recipes, not one recipe
        serializer = RecipeSerializer(recipes, many=True)
        return Response(serializer.data)

    # POST: make a new recipe from the JSON that was sent
    serializer = RecipeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        # 201 means "created"
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    # 400 means "bad request", the errors say what was wrong
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "DELETE"])
def recipe_detail(request, recipe_id):
    try:
        recipe = Recipe.objects.get(id=recipe_id)
    except Recipe.DoesNotExist:
        return Response({"error": "Recipe not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = RecipeSerializer(recipe)
        return Response(serializer.data)

    if request.method == "PUT":
        # PUT sends the whole recipe again with the changes
        serializer = RecipeSerializer(recipe, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE
    recipe.delete()
    # 204 means "done, and there is nothing to send back"
    return Response(status=status.HTTP_204_NO_CONTENT)
