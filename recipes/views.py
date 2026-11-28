import datetime

from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Q

from .models import Recipe, Category


def home(request):
    # the 3 recipes added most recently
    latest_recipes = Recipe.objects.order_by("-added_on")[:3]

    # a normal list of category names, used with the join filter in the template
    category_names = []
    for category in Category.objects.all():
        category_names.append(category.name)

    context = {
        "latest_recipes": latest_recipes,
        "total": Recipe.objects.count(),
        "category_names": category_names,
    }
    return render(request, "recipes/home.html", context)


def about(request):
    return render(request, "recipes/about.html")


def recipe_list(request, only_new=False):
    # only_new comes from urls.py (the extra dictionary in path())
    if only_new:
        title = "New recipes"
        # "new" means added in the last 30 days
        month_ago = timezone.now() - datetime.timedelta(days=30)
        recipes = Recipe.objects.filter(added_on__gte=month_ago)
    else:
        title = "All recipes"
        recipes = Recipe.objects.all()

    context = {
        "title": title,
        "recipes": recipes,
    }
    return render(request, "recipes/recipe_list.html", context)


def recipe_detail(request, recipe_id):
    # get_object_or_404 shows the "Page not found" page if there is no recipe with this id
    recipe = get_object_or_404(Recipe, id=recipe_id)
    return render(request, "recipes/recipe_detail.html", {"recipe": recipe})


def recipe_json(request, recipe_id):
    try:
        recipe = Recipe.objects.get(id=recipe_id)
    except Recipe.DoesNotExist:
        return JsonResponse({"error": "Recipe not found"}, status=404)

    # JsonResponse needs a dictionary, so I copy the fields into one
    data = {
        "id": recipe.id,
        "title": recipe.title,
        "cook": recipe.cook,
        "ingredients": recipe.ingredients,
        "published_date": recipe.published_date,
        "prep_minutes": recipe.prep_minutes,
        "cost": recipe.cost,
        "is_vegetarian": recipe.is_vegetarian,
        "category": recipe.category.name,
    }
    return JsonResponse(data)


def search(request):
    # the search word comes from the query string, for example /recipes/search/?q=chicken
    query = request.GET.get("q", "")
    results = []
    if query != "":
        # Q lets me say "title contains the word OR cook contains the word"
        results = Recipe.objects.filter(Q(title__icontains=query) | Q(cook__icontains=query))

    context = {
        "query": query,
        "results": results,
    }
    return render(request, "recipes/search.html", context)


def vegetarian_recipes(request):
    # uses my custom manager from models.py
    recipes = Recipe.vegetarian.all()
    context = {
        "title": "Vegetarian recipes",
        "recipes": recipes,
    }
    return render(request, "recipes/recipe_list.html", context)


def recipe_stats(request):
    # count
    total = Recipe.objects.count()
    vegetarian_count = Recipe.vegetarian.count()

    # filter and exclude
    meat_count = Recipe.objects.filter(is_vegetarian=False).count()
    slow_recipes = Recipe.objects.exclude(prep_minutes__lt=60)

    # order_by, the minus sign means biggest first
    expensive_recipes = Recipe.objects.order_by("-cost")[:3]
    oldest_recipe = Recipe.objects.order_by("published_date").first()

    # the second custom manager
    quick_recipes = Recipe.quick.order_by("prep_minutes")

    # number of recipes in each category, using the relationship
    category_counts = []
    for category in Category.objects.all():
        category_counts.append({"name": category.name, "count": category.recipes.count()})

    # a raw SQL query. raw() still gives back Recipe objects.
    # the %s is filled in by Django from the list, never put the number straight into the text
    sql_recipes = Recipe.objects.raw(
        "SELECT * FROM recipes_recipe WHERE prep_minutes > %s ORDER BY prep_minutes DESC",
        [45],
    )

    context = {
        "total": total,
        "vegetarian_count": vegetarian_count,
        "meat_count": meat_count,
        "slow_recipes": slow_recipes,
        "expensive_recipes": expensive_recipes,
        "oldest_recipe": oldest_recipe,
        "quick_recipes": quick_recipes,
        "category_counts": category_counts,
        "sql_recipes": sql_recipes,
    }
    return render(request, "recipes/recipe_stats.html", context)


def category_list(request):
    categories = Category.objects.all()
    return render(request, "recipes/category_list.html", {"categories": categories})


def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    # all the recipes in this category (from related_name="recipes" in models.py)
    recipes = category.recipes.all()
    context = {
        "category": category,
        "recipes": recipes,
    }
    return render(request, "recipes/category_detail.html", context)


def suggest_recipe(request):
    # GET shows the form, POST means the form was sent
    if request.method == "POST":
        title = request.POST.get("title", "")
        return render(request, "recipes/suggest_thanks.html", {"title": title})
    return render(request, "recipes/suggest_recipe.html")


def old_recipe_list(request):
    # this page moved, so send the visitor to the new address
    return redirect("recipes:recipe_list")
