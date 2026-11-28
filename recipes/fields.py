from django import forms


class MinutesField(forms.CharField):
    """A form field for cooking times.

    People can write the time in different ways: 90, 45m, 45 min, 1h or 1h 30m.
    The field turns all of them into a whole number of minutes (90, 45, 45, 60, 90)
    and checks that the time is between 1 minute and one day.
    """

    error_text = "Write the time like 45, 45m, 1h or 1h 30m."

    def __init__(self, *args, **kwargs):
        # "1h 30m" is short, 20 characters is more than enough
        kwargs["max_length"] = 20
        super().__init__(*args, **kwargs)

    def clean(self, value):
        # the normal CharField checks first (required, max_length)
        value = super().clean(value)
        if value == "":
            return value

        # small letters and no spaces, so "1H 30M" becomes "1h30m"
        text = value.lower().replace(" ", "")
        # "45min" means the same as "45m"
        if text.endswith("min"):
            text = text[:-3] + "m"

        if text.isdigit():
            # only a number, like "90"
            minutes = int(text)
        else:
            minutes = self.read_hours_and_minutes(text)

        if minutes == 0:
            raise forms.ValidationError("The time must be at least 1 minute.")
        if minutes > 1440:
            raise forms.ValidationError("The time can't be more than one day (24h).")

        # this number is what gets saved in prep_minutes
        return minutes

    def read_hours_and_minutes(self, text):
        # text looks like "1h30m", "1h", "45m" or "2h5m" (the spaces are already gone)
        hours = 0
        minutes = 0

        if "h" in text:
            parts = text.split("h")
            # there must be exactly one h, with a number in front of it
            if len(parts) != 2 or not parts[0].isdigit():
                raise forms.ValidationError(self.error_text)
            hours = int(parts[0])
            # what is left after the h, for example "30m" or ""
            text = parts[1]

        if text != "":
            # the rest must be a number with m at the end
            if not text.endswith("m") or not text[:-1].isdigit():
                raise forms.ValidationError(self.error_text)
            minutes = int(text[:-1])

        return hours * 60 + minutes
