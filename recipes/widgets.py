import datetime

from django import forms


class DatePickerInput(forms.DateInput):
    """A date box that opens the browser's own calendar.

    Options:
      min_date  the earliest date you can pick, e.g. "2000-01-01"
      max_date  the latest date you can pick, or "today" for today's date
    """

    # this makes the html <input type="date">, the browser draws the calendar
    input_type = "date"

    def __init__(self, attrs=None, min_date=None, max_date=None):
        # the date box always sends and shows dates as year-month-day
        super().__init__(attrs=attrs, format="%Y-%m-%d")
        self.min_date = min_date
        self.max_date = max_date

    def get_context(self, name, value, attrs):
        # get_context is called every time the widget is drawn on a page
        context = super().get_context(name, value, attrs)
        if self.min_date:
            context["widget"]["attrs"]["min"] = str(self.min_date)
        if self.max_date == "today":
            # worked out each time, so it is always the real today
            context["widget"]["attrs"]["max"] = str(datetime.date.today())
        elif self.max_date:
            context["widget"]["attrs"]["max"] = str(self.max_date)
        return context
