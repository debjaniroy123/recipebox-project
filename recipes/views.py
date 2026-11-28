import datetime

from django.http import Http404, JsonResponse
from django.shortcuts import render, redirect

# There is no database yet, so the recipes are kept in a normal Python list for now.
# Each recipe is a dictionary. This gets replaced by a real model later.
RECIPES = [
    {
        "id": 1,
        "title": "chicken biryani",
        "cook": "Ayesha Rahman",
        "published": datetime.date(2023, 4, 21),
        "prep_minutes": 90,
        "cost": 950.5,
        "is_new": False,
        "tags": ["rice", "chicken", "eid"],
        "description": "Rice and chicken cooked in layers with spices, fried onions and a little ghee. "
                       "It takes time, but it is the best dish for a family dinner.",
    },
    {
        "id": 2,
        "title": "masoor dal",
        "cook": "Tanvir Hasan",
        "published": datetime.date(2024, 3, 12),
        "prep_minutes": 35,
        "cost": 120,
        "is_new": True,
        "tags": ["lentils", "everyday", "vegetarian"],
        "description": "Red lentils boiled soft and finished with garlic and cumin fried in oil.",
    },
    {
        "id": 3,
        "title": "vegetable khichuri",
        "cook": "Ayesha Rahman",
        "published": datetime.date(2022, 7, 30),
        "prep_minutes": 45,
        "cost": 260.75,
        "is_new": False,
        "tags": ["rice", "rainy day"],
        "description": "",
    },
    {
        "id": 4,
        "title": "beef bhuna",
        "cook": "Karim Uddin",
        "published": datetime.date(2021, 8, 6),
        "prep_minutes": 120,
        "cost": 1400,
        "is_new": False,
        "tags": [],
        "description": "Beef cooked slowly with onion, ginger and garlic until the sauce is thick and dark.",
    },
    {
        "id": 5,
        "title": "mango lassi",
        "cook": "Nusrat Jahan",
        "published": datetime.date(2024, 1, 20),
        "prep_minutes": 10,
        "cost": 150,
        "is_new": True,
        "tags": ["drink", "summer"],
        "description": "Ripe mango blended with yogurt, a little sugar and ice.",
    },
]


def find_recipe(recipe_id):
    # go through the list and return the recipe with this id, or None
    for recipe in RECIPES:
        if recipe["id"] == recipe_id:
            return recipe
    return None


def home(request):
    # the last two recipes in the list are shown on the home page
    context = {
        "latest_recipes": RECIPES[-2:],
        "total": len(RECIPES),
    }
    return render(request, "recipes/home.html", context)


def about(request):
    return render(request, "recipes/about.html")


def recipe_list(request, only_new=False):
    # only_new comes from urls.py (the extra dictionary in path())
    if only_new:
        title = "New recipes"
        recipes = []
        for recipe in RECIPES:
            if recipe["is_new"]:
                recipes.append(recipe)
    else:
        title = "All recipes"
        recipes = RECIPES

    context = {
        "title": title,
        "recipes": recipes,
    }
    return render(request, "recipes/recipe_list.html", context)


def recipe_detail(request, recipe_id):
    # recipe_id comes from the url, for example /recipes/3/ gives recipe_id = 3
    recipe = find_recipe(recipe_id)
    if recipe is None:
        raise Http404("Recipe not found")
    return render(request, "recipes/recipe_detail.html", {"recipe": recipe})


def recipe_json(request, recipe_id):
    recipe = find_recipe(recipe_id)
    if recipe is None:
        return JsonResponse({"error": "Recipe not found"}, status=404)
    # JsonResponse can turn dates into text by itself
    return JsonResponse(recipe)


def search(request):
    # the search word comes from the query string, for example /recipes/search/?q=chicken
    query = request.GET.get("q", "")
    results = []
    if query != "":
        for recipe in RECIPES:
            if query.lower() in recipe["title"].lower() or query.lower() in recipe["cook"].lower():
                results.append(recipe)

    context = {
        "query": query,
        "results": results,
    }
    return render(request, "recipes/search.html", context)


def suggest_recipe(request):
    # GET shows the form, POST means the form was sent
    if request.method == "POST":
        title = request.POST.get("title", "")
        return render(request, "recipes/suggest_thanks.html", {"title": title})
    return render(request, "recipes/suggest_recipe.html")


def old_recipe_list(request):
    # this page moved, so send the visitor to the new address
    return redirect("recipes:recipe_list")
