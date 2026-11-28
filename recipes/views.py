from django.http import HttpResponse, Http404, JsonResponse
from django.shortcuts import redirect
from django.urls import reverse
from django.middleware.csrf import get_token
from django.utils.html import escape

# There is no database yet, so the recipes are kept in a normal Python list for now.
# Each recipe is a dictionary. This gets replaced by a real model later.
RECIPES = [
    {"id": 1, "title": "Chicken Biryani", "cook": "Ayesha Rahman", "minutes": 90, "is_new": False},
    {"id": 2, "title": "Masoor Dal", "cook": "Tanvir Hasan", "minutes": 35, "is_new": True},
    {"id": 3, "title": "Vegetable Khichuri", "cook": "Ayesha Rahman", "minutes": 45, "is_new": False},
    {"id": 4, "title": "Beef Bhuna", "cook": "Karim Uddin", "minutes": 120, "is_new": False},
    {"id": 5, "title": "Mango Lassi", "cook": "Nusrat Jahan", "minutes": 10, "is_new": True},
]


def find_recipe(recipe_id):
    # go through the list and return the recipe with this id, or None
    for recipe in RECIPES:
        if recipe["id"] == recipe_id:
            return recipe
    return None


def menu():
    # links at the top of every page, built from the url names (not typed by hand)
    html = "<p>"
    html = html + '<a href="' + reverse("recipes:home") + '">Home</a> | '
    html = html + '<a href="' + reverse("recipes:recipe_list") + '">All recipes</a> | '
    html = html + '<a href="' + reverse("recipes:new_recipes") + '">New recipes</a> | '
    html = html + '<a href="' + reverse("recipes:suggest_recipe") + '">Suggest a recipe</a> | '
    html = html + '<a href="' + reverse("recipes:about") + '">About</a>'
    html = html + "</p><hr>"
    return html


def home(request):
    html = menu()
    html = html + "<h1>Welcome to Recipe Box</h1>"
    html = html + "<p>A small recipe website. Have a look at our recipes.</p>"
    html = html + '<form action="' + reverse("recipes:search") + '" method="get">'
    html = html + '<input type="text" name="q" placeholder="Search recipes"> '
    html = html + "<button type=\"submit\">Search</button></form>"
    return HttpResponse(html)


def about(request):
    html = menu()
    html = html + "<h1>About</h1>"
    html = html + "<p>Recipe Box is a practice project for learning Django.</p>"
    return HttpResponse(html)


def recipe_list(request, only_new=False):
    # only_new comes from urls.py (the extra dictionary in path())
    if only_new:
        title = "New recipes"
    else:
        title = "All recipes"

    html = menu()
    html = html + "<h1>" + title + "</h1><ul>"
    for recipe in RECIPES:
        if only_new and not recipe["is_new"]:
            continue
        link = reverse("recipes:recipe_detail", args=[recipe["id"]])
        html = html + '<li><a href="' + link + '">' + recipe["title"] + "</a> by " + recipe["cook"] + "</li>"
    html = html + "</ul>"
    return HttpResponse(html)


def recipe_detail(request, recipe_id):
    # recipe_id comes from the url, for example /recipes/3/ gives recipe_id = 3
    recipe = find_recipe(recipe_id)
    if recipe is None:
        raise Http404("Recipe not found")

    html = menu()
    html = html + "<h1>" + recipe["title"] + "</h1>"
    html = html + "<p>Cook: " + recipe["cook"] + "</p>"
    html = html + "<p>Time: " + str(recipe["minutes"]) + " minutes</p>"
    json_link = reverse("recipes:recipe_json", args=[recipe["id"]])
    html = html + '<p><a href="' + json_link + '">See this recipe as JSON</a></p>'
    return HttpResponse(html)


def recipe_json(request, recipe_id):
    recipe = find_recipe(recipe_id)
    if recipe is None:
        return JsonResponse({"error": "Recipe not found"}, status=404)
    return JsonResponse(recipe)


def search(request):
    # the search word comes from the query string, for example /recipes/search/?q=chicken
    query = request.GET.get("q", "")

    html = menu()
    # escape() stops people from putting their own HTML into the page
    html = html + "<h1>Search results for: " + escape(query) + "</h1><ul>"
    found = 0
    for recipe in RECIPES:
        if query.lower() in recipe["title"].lower() or query.lower() in recipe["cook"].lower():
            link = reverse("recipes:recipe_detail", args=[recipe["id"]])
            html = html + '<li><a href="' + link + '">' + recipe["title"] + "</a></li>"
            found = found + 1
    html = html + "</ul>"
    if found == 0:
        html = html + "<p>No recipes found.</p>"
    return HttpResponse(html)


def suggest_recipe(request):
    # GET shows the form, POST means the form was sent
    if request.method == "POST":
        title = request.POST.get("title", "")
        html = menu()
        html = html + "<h1>Thank you!</h1>"
        html = html + "<p>We got your suggestion: " + escape(title) + "</p>"
        return HttpResponse(html)

    # Django needs a csrf token in every POST form (a safety check)
    token = get_token(request)
    html = menu()
    html = html + "<h1>Suggest a recipe</h1>"
    html = html + '<form method="post">'
    html = html + '<input type="hidden" name="csrfmiddlewaretoken" value="' + token + '">'
    html = html + '<input type="text" name="title" placeholder="Name of the dish"> '
    html = html + '<button type="submit">Send</button></form>'
    return HttpResponse(html)


def old_recipe_list(request):
    # this page moved, so send the visitor to the new address
    return redirect("recipes:recipe_list")
