from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

# the same helper the recipes forms use, so these forms look the same
from recipes.forms import add_bootstrap_classes
from .models import Profile


class LoginForm(AuthenticationForm):
    # Django's own login form, I only add the Bootstrap classes
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)


class SignupForm(UserCreationForm):
    # UserCreationForm already has username, password1 and password2.
    # I add an email field, because the activation email will need it later
    email = forms.EmailField(required=True, help_text="We will send important emails here.")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ["username", "email"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)

    def clean_email(self):
        # two accounts with the same email would be confusing
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("There is already an account with this email.")
        return email


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["phone", "address", "bio"]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 2}),
            "bio": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)
