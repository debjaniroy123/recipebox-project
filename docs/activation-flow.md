# Sign Up and Email Activation Flow

How a new user goes from the sign up page to being logged in.

```mermaid
flowchart TD
    A[Visitor opens /accounts/signup/] --> B[Fills in username, email and password twice]
    B --> C{Is the form valid?}
    C -- No --> D[Show the form again with the errors]
    D --> B
    C -- Yes --> E[Save the user with is_active = False]
    E --> F[Make uid and token]
    F --> G[Send email with the link /accounts/activate/uid/token/]
    G --> H[Show the Check your email page]
    H --> I[User clicks the link in the email]
    I --> J{Does the uid match a user and is the token right?}
    J -- No --> K[Show the Link not valid page]
    J -- Yes --> L[Set is_active = True and save]
    L --> M[Message: Your account is active now]
    M --> N[Go to the login page]
    N --> O[User logs in]
    O --> P[Home page shows Hello, username]
```


## Step by step

1. The visitor opens the sign up page and fills in a username, an email address and the password two times.
2. Django checks the form: the username must be free, the email must look right and not belong to another account, the two passwords must match, and the password must not be too short, too common or only numbers.
3. If something is wrong, the same page shows again with a message under each wrong field.
4. If everything is right, the user is saved with is_active set to False. The account exists, but it can't log in yet.
5. The view makes two things for the link:
   - uid: the user's id number encoded with urlsafe_base64_encode, so it can go in a web address.
   - token: a code from default_token_generator. It is made from the user's id, password hash, last login time and the current time, and it is signed with the SECRET_KEY, so nobody can make one by hand.
6. The email with the link is sent. On my computer the console email backend prints it in the terminal where runserver is running.
7. The visitor sees a page telling them to check their email.
8. The visitor opens the link.
9. The activate view decodes the uid, finds the user and checks the token with check_token.
10. If the user doesn't exist or the token is wrong (changed or too old), the "Link not valid" page is shown.
11. If it's right, is_active becomes True and the user is saved.
12. A green message says the account is active, and the visitor is sent to the login page.
13. The user logs in with their username and password and is sent to the home page, where the menu shows "Hello, username".

Trying to log in before step 11 gives the normal "Please enter a correct username and password" error, because Django doesn't let inactive users log in.

The token stops working after the user logs in, because the last login time is part of it. Tokens are also only valid for a limited time (PASSWORD_RESET_TIMEOUT, 3 days by default).
