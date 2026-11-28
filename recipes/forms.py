import datetime

from django import forms

from .models import Recipe, Category
from .fields import MinutesField
from .widgets import DatePickerInput

def add_bootstrap_classes(form):
    # Bootstrap needs a css class on every input to style it.
    # instead of writing attrs for every single field, this loop does it for the whole form
    for field in form.fields.values():
        widget = field.widget
        if isinstance(widget, forms.CheckboxInput):
            widget.attrs["class"] = "form-check-input"
        elif isinstance(widget, forms.Select):
            widget.attrs["class"] = "form-select"
        else:
            widget.attrs["class"] = "form-control"


# the choices for the subject drop-down: (value saved, text shown)
SUBJECT_CHOICES = [
    ("Question about a recipe", "A question about a recipe"),
    ("Suggestion", "A suggestion for the website"),
    ("Website problem", "A problem with the website"),
    ("Other", "Something else"),
]


class ContactForm(forms.Form):
    # a normal Form, not a ModelForm, so every field is written out by hand

    # CharField: one line of text. max_length is checked when the form is sent
    name = forms.CharField(label="Your name", max_length=100)

    # EmailField checks that it looks like an email address
    email = forms.EmailField(
        label="Your email",
        help_text="We only use it to reply to you.",
    )

    # ChoiceField shows a drop-down list
    subject = forms.ChoiceField(choices=SUBJECT_CHOICES)

    # the same CharField, but with a Textarea widget so it is a big box
    message = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 5, "cols": 40}),
        max_length=2000,
        help_text="Please write at least 3 words.",
    )

    # BooleanField is a checkbox. required=False, or it would have to be ticked
    # label_suffix changes the ":" after the label, here it becomes "?"
    wants_reply = forms.BooleanField(
        label="Do you want a reply",
        label_suffix="?",
        required=False,
        initial=True,
    )

    def __init__(self, *args, **kwargs):
        # first let Django build the form as normal
        super().__init__(*args, **kwargs)
        # then change a few things: grey example text inside the boxes
        self.fields["name"].widget.attrs["placeholder"] = "e.g. Rahim Ahmed"
        self.fields["email"].widget.attrs["placeholder"] = "you@example.com"
        # and the subject that is picked when the page opens
        self.fields["subject"].initial = "Question about a recipe"
        add_bootstrap_classes(self)

    def clean_message(self):
        # Django runs clean_<field name>() by itself, after the normal checks
        message = self.cleaned_data["message"]
        words = message.split()
        if len(words) < 3:
            raise forms.ValidationError("Your message is too short. Please write at least 3 words.")
        # whatever I return here is what ends up in cleaned_data
        return message


# ---------- ModelForms ----------
# a ModelForm makes its fields from a model, so I don't have to write them again


class RecipeForm(forms.ModelForm):
    # my own field from fields.py replaces the normal one for prep_minutes
    prep_minutes = MinutesField(label="Time", help_text="How long it takes, like 45, 45m, 1h or 1h 30m.")

    class Meta:
        model = Recipe
        # the fields shown in the form, in this order
        fields = ["title", "cook", "description", "ingredients", "instructions", "published_date", "prep_minutes", "cost", "is_vegetarian", "category"]
        # change some labels and help texts without touching the model
        labels = {
            "published_date": "Date published",
            "is_vegetarian": "Vegetarian (no meat or fish)",
        }
        help_texts = {
            "cost": "About how much the ingredients cost, in Taka.",
        }
        # widgets decide how each field looks in the html
        widgets = {
            # built-in widgets with my own settings (attrs become html attributes)
            "title": forms.TextInput(attrs={"size": 40}),
            "description": forms.Textarea(attrs={"rows": 4, "cols": 40}),
            "ingredients": forms.Textarea(attrs={"rows": 6, "cols": 40}),
            "instructions": forms.Textarea(attrs={"rows": 8, "cols": 40}),
            "cost": forms.NumberInput(attrs={"min": 0, "step": "0.01"}),
            # my own widget from widgets.py, with its two options
            "published_date": DatePickerInput(min_date="2000-01-01", max_date="today"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)

    def clean_published_date(self):
        # the max option only stops the calendar, someone could still type a date by hand,
        # so check it here as well
        published_date = self.cleaned_data["published_date"]
        if published_date > datetime.date.today():
            raise forms.ValidationError("The date can't be in the future.")
        return published_date


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "description"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)


class RecipeQuickEditForm(forms.ModelForm):
    # a "partial" form: only two fields of the Recipe model
    # the other fields are not in the form, so saving it doesn't change them
    class Meta:
        model = Recipe
        fields = ["cost", "is_vegetarian"]
        labels = {
            "is_vegetarian": "Vegetarian (no meat or fish)",
        }
        widgets = {
            "cost": forms.NumberInput(attrs={"min": 0, "step": "0.01"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)
