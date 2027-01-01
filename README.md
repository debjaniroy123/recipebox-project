# Recipe Box

Recipe Box is a small recipe website made with Python and Django. You can browse and search recipes, sign up, save your favourite recipes, and use the same data through a JSON API.

I built it during my internship, one part of the NSDA "Web Application Development with Python" (Level 4) course at a time. Each unit added a new feature, so the commit history follows the course.

Demo video: DEMO-LINK


## Features

Unit 01: Django environment
- A Django 5.2 project in its own virtual environment, with requirements.txt

Unit 02: URLs, views, templates and static files
- Home, about, recipe list, recipe detail, search and suggest-a-recipe pages
- One shared layout (base.html) that every page extends
- Built-in template filters for dates, text, lists and numbers
- CSS, JavaScript and an SVG logo as static files

Unit 03: Models
- Category and Recipe models with a ForeignKey, shown in the admin panel
- Custom managers (vegetarian recipes and quick recipes) and a stats page that uses many kinds of queries, including raw SQL
- Class-based views (ListView, DetailView, CreateView, UpdateView, DeleteView) and my own mixin

Unit 04: Forms
- A contact form written by hand, with its own validation, saved to the database
- ModelForms for recipes and categories, and a small form that only changes the cost and the vegetarian tick
- A custom time field that understands 45, 45m, 1h and 1h 30m, and a custom date picker widget

Unit 05: User interface
- Bootstrap 5 on every page, a menu that folds up on phones, recipe cards and tables
- Messages after saving, deleting and sending forms

Unit 06: User management
- Sign up, log in and log out
- New accounts are activated with a link sent by email
- A profile page for each user
- Saving and removing favourite recipes, a "My favourites" page and an email when you save one

Unit 07: REST API
- Recipes and categories as JSON with Django REST Framework
- Function views, APIView, mixins and generic views
- Token login, search, filters, sorting and pages of 5 results

Unit 08: Final project
- Requirements (SRS), a class diagram and the sign up flow in the docs folder
- Settings that read the secret key, DEBUG and allowed hosts from environment variables
- Settings tested with DEBUG turned off, and a custom 404 page
- Sample recipes that can be loaded with one command


## Built with

- Python 3 and Django 5.2
- SQLite
- Bootstrap 5.3 (from a CDN)
- Django REST Framework and django-filter
- Git and GitHub


## How to run it on your computer

1. Get the code and go into the folder:

```
git clone <the address of this repo>
cd recipebox-project
```

2. Make a virtual environment and turn it on (Windows PowerShell):

```
py -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Install the packages:

```
pip install -r requirements.txt
```

4. Make the database and an admin user:

```
python manage.py migrate
python manage.py createsuperuser
```

5. Load the sample recipes (12 recipes in 3 categories):

```
python manage.py loaddata sample_recipes
```

6. Start the server:

```
python manage.py runserver
```

7. Open http://127.0.0.1:8000 in the browser. The admin panel is at http://127.0.0.1:8000/admin/.

Emails (account activation and saved recipes) are printed in the terminal where runserver is running, not really sent.


## Main pages

```
/                            home
/recipes/                    all recipes
/recipes/new/                recipes added in the last 30 days
/recipes/vegetarian/         vegetarian recipes
/recipes/search/?q=word      search by title or cook
/recipes/add/                add a recipe (log in first)
/categories/                 all categories
/stats/                      recipe stats
/contact/                    contact form
/accounts/signup/            sign up
/accounts/login/             log in
/accounts/profile/           my profile
/accounts/favorites/         my saved recipes
/admin/                      the Django admin panel
```


## API

Anyone can read. Adding and changing need a token (or being logged in), and only staff can delete.

```
GET     /api/recipes/                 list of recipes, 5 per page
POST    /api/recipes/                 add a recipe
GET     /api/recipes/<id>/            one recipe
PUT     /api/recipes/<id>/            change a recipe (all fields)
PATCH   /api/recipes/<id>/            change some fields of a recipe
DELETE  /api/recipes/<id>/            delete a recipe (staff only)
GET     /api/categories/              list of categories
POST    /api/categories/              add a category
GET     /api/categories/<id>/         one category
PUT     /api/categories/<id>/         change a category
DELETE  /api/categories/<id>/         delete a category (staff only)
POST    /api/token/                   send username and password, get a token
```

Search, filter, sort and pages for the recipe list:

```
/api/recipes/?search=chicken
/api/recipes/?category=1
/api/recipes/?is_vegetarian=true
/api/recipes/?ordering=cost
/api/recipes/?ordering=-published_date
/api/recipes/?page=2
```

Example with PowerShell:

```
$answer = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/token/ -Body @{username="admin"; password="your-password"}
$headers = @{Authorization = "Token " + $answer.token}
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/recipes/ -Headers $headers
```


## Project structure

```
recipe_project\     settings and the main urls.py
recipes\            recipes, categories, contact form, managers, forms, custom field and widget
accounts\           sign up, login, activation, profile and favourites
api\                serializers, API views, permissions
templates\          base.html, the form layout, the 404 page
static\             css, js and the logo
docs\               SRS and diagrams
```


## Docs

- [Software Requirements Specification](docs/SRS.md)
- [Class diagram](docs/class-diagram.md)
- [Sign up and activation flow](docs/activation-flow.md)
