import datetime

from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin

from .models import Recipe, Category, ContactMessage
from .forms import ContactForm, RecipeForm, CategoryForm, RecipeQuickEditForm
from accounts.models import Favorite


# my own small mixin. A mixin is a class that adds one extra thing to other classes.
# this one puts page_title into the template context, so every page can show a heading
class PageTitleMixin:
    page_title = ""

    def get_page_title(self):
        return self.page_title

    def get_context_data(self, **kwargs):
        # first get the normal context from the view, then add my value to it
        context = super().get_context_data(**kwargs)
        context["page_title"] = self.get_page_title()
        return context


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


# ---------- class based views for the recipes ----------

class RecipeListView(PageTitleMixin, ListView):
    model = Recipe
    template_name = "recipes/recipe_list.html"
    # the name of the list in the template (otherwise it would be object_list)
    context_object_name = "recipes"
    page_title = "All recipes"

    def get_queryset(self):
        # only_new comes from urls.py, the same as before. In a class it is in self.kwargs
        if self.kwargs.get("only_new"):
            month_ago = timezone.now() - datetime.timedelta(days=30)
            return Recipe.objects.filter(added_on__gte=month_ago)
        return Recipe.objects.all()

    def get_page_title(self):
        if self.kwargs.get("only_new"):
            return "New recipes"
        return self.page_title


class RecipeDetailView(DetailView):
    model = Recipe
    template_name = "recipes/recipe_detail.html"
    context_object_name = "recipe"
    # my url uses <int:recipe_id>, the default name would be pk
    pk_url_kwarg = "recipe_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # did the logged in user save this recipe already? (for the remove button)
        is_saved = False
        if self.request.user.is_authenticated:
            is_saved = Favorite.objects.filter(user=self.request.user, recipe=self.object).exists()
        context["is_saved"] = is_saved
        return context


# LoginRequiredMixin has to be first. If nobody is logged in it sends them to LOGIN_URL.
class RecipeCreateView(LoginRequiredMixin, SuccessMessageMixin, PageTitleMixin, CreateView):
    model = Recipe
    # use my ModelForm from forms.py instead of a list of fields
    form_class = RecipeForm
    template_name = "recipes/recipe_form.html"
    page_title = "Add a recipe"
    # SuccessMessageMixin shows this after saving. %(title)s is filled in with the recipe's title
    success_message = "The recipe \"%(title)s\" was added."
    # after saving it goes to recipe.get_absolute_url()


class RecipeUpdateView(LoginRequiredMixin, SuccessMessageMixin, PageTitleMixin, UpdateView):
    model = Recipe
    form_class = RecipeForm
    template_name = "recipes/recipe_form.html"
    pk_url_kwarg = "recipe_id"
    page_title = "Edit recipe"
    success_message = "The recipe \"%(title)s\" was saved."


class RecipeDeleteView(LoginRequiredMixin, SuccessMessageMixin, PageTitleMixin, DeleteView):
    model = Recipe
    template_name = "recipes/recipe_confirm_delete.html"
    pk_url_kwarg = "recipe_id"
    page_title = "Delete recipe"
    success_message = "The recipe was deleted."
    # reverse_lazy, because urls.py isn't loaded yet when this class is read
    success_url = reverse_lazy("recipes:recipe_list")


# ---------- function views ----------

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
        "page_title": "Vegetarian recipes",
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


@login_required
def category_add(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            # a ModelForm can save itself, and gives back the new object
            category = form.save()
            messages.success(request, "The category " + category.name + " was added.")
            return redirect("recipes:category_detail", category_id=category.id)
    else:
        form = CategoryForm()

    context = {
        "form": form,
        "page_title": "Add a category",
    }
    return render(request, "recipes/category_form.html", context)


@login_required
def category_edit(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == "POST":
        # instance=category means "change this category" instead of making a new one
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "The category was saved.")
            return redirect("recipes:category_detail", category_id=category.id)
    else:
        # the form starts filled in with the category's current values
        form = CategoryForm(instance=category)

    context = {
        "form": form,
        "page_title": "Edit category",
        "category": category,
    }
    return render(request, "recipes/category_form.html", context)


@login_required
def recipe_quick_edit(request, recipe_id):
    # a quick page to change only the cost and the vegetarian tick
    recipe = get_object_or_404(Recipe, id=recipe_id)
    if request.method == "POST":
        form = RecipeQuickEditForm(request.POST, instance=recipe)
        if form.is_valid():
            form.save()
            messages.success(request, "The cost and the vegetarian tick were saved.")
            return redirect("recipes:recipe_detail", recipe_id=recipe.id)
    else:
        form = RecipeQuickEditForm(instance=recipe)

    context = {
        "form": form,
        "recipe": recipe,
    }
    return render(request, "recipes/recipe_quick_edit.html", context)


def suggest_recipe(request):
    # GET shows the form, POST means the form was sent
    if request.method == "POST":
        title = request.POST.get("title", "")
        return render(request, "recipes/suggest_thanks.html", {"title": title})
    return render(request, "recipes/suggest_recipe.html")


def contact(request):
    if request.method == "POST":
        # the form was sent: fill the form with what the user typed
        form = ContactForm(request.POST)
        if form.is_valid():
            # cleaned_data has the checked values
            ContactMessage.objects.create(
                name=form.cleaned_data["name"],
                email=form.cleaned_data["email"],
                subject=form.cleaned_data["subject"],
                message=form.cleaned_data["message"],
            )
            # a message that shows once on the next page, as a green Bootstrap alert
            messages.success(request, "Thank you! Your message was sent.")
            # redirect after saving, so refreshing the page doesn't send it twice
            return redirect("recipes:contact")
        # if it's not valid, we fall through and show the form again with the errors
        messages.error(request, "The message was not sent. Please fix the errors below.")
    else:
        # first visit (GET): an empty form
        form = ContactForm()

    return render(request, "recipes/contact.html", {"form": form})


def old_recipe_list(request):
    # this page moved, so send the visitor to the new address
    return redirect("recipes:recipe_list")
