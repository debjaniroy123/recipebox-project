# Class Diagram

This shows the models (database tables) of Recipe Box and how they are connected. GitHub draws the Mermaid code below as a picture. In VS Code you need a Markdown preview extension that supports Mermaid.

```mermaid
classDiagram
    class User {
        <<from Django>>
        id
        username
        email
        password
        is_active
        is_staff
        date_joined
    }

    class Category {
        id
        name : CharField
        description : TextField
    }

    class Recipe {
        id
        title : CharField
        cook : CharField
        description : TextField
        ingredients : TextField
        instructions : TextField
        published_date : DateField
        prep_minutes : PositiveIntegerField
        cost : DecimalField
        is_vegetarian : BooleanField
        added_on : DateTimeField
        category : ForeignKey
        get_absolute_url()
    }

    class Profile {
        id
        user : OneToOneField
        phone : CharField
        address : TextField
        bio : TextField
    }

    class Favorite {
        id
        user : ForeignKey
        recipe : ForeignKey
        saved_on : DateTimeField
    }

    class ContactMessage {
        id
        name : CharField
        email : EmailField
        subject : CharField
        message : TextField
        sent_on : DateTimeField
    }

    class Token {
        <<from DRF>>
        key
        user : OneToOneField
        created
    }

    Category "1" --> "many" Recipe : has
    User "1" --> "1" Profile : has
    User "1" --> "many" Favorite : saves
    Recipe "1" --> "many" Favorite : is in
    User "1" --> "1" Token : has
```


## In words

Category and Recipe (recipes app)
- One category has many recipes, and every recipe belongs to exactly one category. This is a ForeignKey on Recipe.
- If a category is deleted, its recipes are deleted too (on_delete=CASCADE).
- From a category, its recipes are category.recipes.all(). From a recipe, its category is recipe.category.

Recipe also has three managers: objects (all recipes), vegetarian (only vegetarian recipes) and quick (30 minutes or less).

ContactMessage (recipes app)
- Stands on its own, it isn't linked to anything. It keeps the messages from the contact page.

User and Profile (accounts app)
- User is Django's own model, so I didn't write it. Profile adds the extra details.
- One user has one profile (OneToOneField). The profile is made the first time the user opens their profile page.
- From a user, the profile is user.profile.

Favorite (accounts app)
- Favorite connects a user and a recipe. A user can save many recipes, and a recipe can be saved by many users.
- unique_together = ["user", "recipe"] stops the same user from saving the same recipe twice.
- Removing a recipe from the favourites deletes the Favorite row. The recipe itself stays.
- From a user: user.favorites.all(). From a recipe: recipe.favorites.all().

Token (Django REST Framework)
- Also not written by me. Each user can have one API token, made the first time they ask for one at /api/token/.
