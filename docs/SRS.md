# Software Requirements Specification: Recipe Box

Version 1.0, November 2026


## 1. Introduction

### 1.1 Purpose

This document describes what the Recipe Box web application does. It lists who uses it, what they can do with it, and what it needs to work well. I wrote it for my supervisor and for anyone who wants to understand or rebuild the project.

### 1.2 Scope

Recipe Box is a small recipe website. Visitors can browse and search recipes. Members can sign up, save their favourite recipes, and keep a profile. Staff manage the recipes and categories. The same data is also available as a JSON API, so other programs (for example a mobile app) could use it.

The app was built step by step during my internship, one syllabus unit at a time, with Python and Django.

### 1.3 Words used in this document

- Visitor: anyone who opens the site without logging in.
- Member: a visitor who has made an account and activated it.
- Staff: a member with staff rights (is_staff), who can use the admin panel.
- Favourite: a recipe a member has saved to their own list.
- API: the part of the app that answers with JSON instead of web pages.
- Token: a secret code a program sends with each API request to prove who it is.


## 2. Overall description

### 2.1 Users

- Visitors want to find recipes to cook.
- Members want to save the recipes they like and find them again later.
- Staff want to add, edit and delete recipes and categories and read contact messages.
- Developers want to read and change the data through the API.

### 2.2 How it runs

- The app is a Django 5.2 project with three apps: recipes, accounts and api.
- The data is stored in a SQLite database.
- The pages use Django templates with Bootstrap 5, so they work on phones and computers.
- The API uses Django REST Framework.
- It runs on my computer with runserver. The settings are ready for a real server (secret key, DEBUG and allowed hosts come from environment variables), but it is not put online.

### 2.3 Assumptions

- Users have a modern web browser with JavaScript turned on (needed for the mobile menu and the date picker).
- While developing, emails are printed in the terminal instead of being really sent.


## 3. Functional requirements

### 3.1 Browsing and searching (recipes app)

- FR-1: The home page shows the number of recipes, the category names, a search box and the three newest recipes.
- FR-2: The recipe list shows every recipe as a card with its title, cook, category, time, cost and whether it is vegetarian.
- FR-3: There are separate lists for new recipes (added in the last 30 days) and vegetarian recipes.
- FR-4: A recipe's page shows all its details, including the ingredients and the steps.
- FR-5: Visitors can search recipes by title or cook.
- FR-6: The categories page shows every category with its number of recipes, and each category has its own page.
- FR-7: A stats page shows totals, recipes per category, the most expensive and oldest recipes, and quick and slow recipes.
- FR-8: A recipe can also be seen as JSON at /recipes/<id>/json/.

### 3.2 Managing recipes and categories

- FR-9: Logged in users can add, edit and delete recipes. Deleting asks for confirmation first.
- FR-10: Logged in users can add and edit categories.
- FR-11: Logged in users can quickly change only a recipe's cost and the vegetarian tick.
- FR-12: The cooking time can be written as 45, 45m, 1h or 1h 30m. It is saved as a number of minutes and must be between 1 minute and 24 hours.
- FR-13: The published date is picked with a calendar and can't be in the future.
- FR-14: After saving or deleting, the site shows a message saying it worked.
- FR-15: Staff can manage all the data in the Django admin panel.

### 3.3 Contact

- FR-16: Visitors can send a message with their name, email, a subject and the message text.
- FR-17: The message must have at least 3 words and a valid email. Errors are shown next to the fields.
- FR-18: Messages are saved in the database and shown in the admin panel.

### 3.4 User accounts (accounts app)

- FR-19: Visitors can sign up with a username, email and password. Two accounts can't use the same email.
- FR-20: A new account is not active. The app sends an email with an activation link.
- FR-21: Clicking the link activates the account. A wrong or changed link shows an error page.
- FR-22: Members can log in and log out. The menu shows "Hello, username" when logged in.
- FR-23: Members have a profile with a phone number, address and a short bio, which they can edit.

### 3.5 Favourites

- FR-24: A member can save a recipe to their favourites from its page, and remove it again.
- FR-25: The same recipe can't be saved twice by the same member. Each recipe page shows how many members saved it.
- FR-26: A member gets an email when they save a recipe.
- FR-27: The "My favourites" page shows only the logged in member's saved recipes.

### 3.6 API (api app)

- FR-28: GET /api/recipes/ and /api/categories/ list the data, five per page.
- FR-29: GET, PUT, PATCH and DELETE work on one recipe at /api/recipes/<id>/, and GET, PUT and DELETE on one category.
- FR-30: Anyone can read. Adding and changing need a logged in user or a token.
- FR-31: Only staff can delete through the API.
- FR-32: POST /api/token/ with a username and password gives back a token.
- FR-33: The recipe list can be searched (?search=), filtered (?category=, ?is_vegetarian=) and sorted (?ordering=cost or published_date).


## 4. Non-functional requirements

- NFR-1 Usability: every page uses the same layout and menu, and the menu collapses into a button on small screens.
- NFR-2 Security: passwords are stored hashed, forms are protected with CSRF tokens, pages that change data need a login, and the secret key and DEBUG can come from environment variables on a real server.
- NFR-3 Reliability: wrong addresses show a "page not found" page instead of crashing, and invalid form or API data gets a clear error message.
- NFR-4 Performance: pages should load in under a second for a small site (a few hundred recipes).
- NFR-5 Maintainability: the code is split into three apps, every model change has a migration, and each step of the project has a guide.
- NFR-6 Portability: it runs on any computer with Python 3.10 or newer (Windows, Linux or macOS), with the same requirements.txt.


## 5. Limitations

- SQLite is fine for a small project but not for many users writing at the same time.
- Emails are only printed to the console. Real sending needs SMTP settings (for example Gmail with an app password).
- There are no photos of the dishes yet.
- Ingredients are plain text, so the site can't make a shopping list or change the amounts for more people.
- Any logged in member can add and edit recipes on the website. On a real site members would only edit their own recipes.
- The site runs only on my own computer, so other people can't open it over the internet.


## 6. Future ideas

- Photos of the dishes with ImageField.
- Ratings and comments on recipes.
- Let members edit only the recipes they added.
- Use PostgreSQL instead of SQLite on the server.
- Send real emails.
