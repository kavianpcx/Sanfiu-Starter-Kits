from django import forms
from django.conf import settings

class ContactForm(forms.Form):
    email = forms.EmailField(max_length=254, widget=forms.EmailInput(attrs={"autocomplete": "email"}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if settings.KIT["key"] == "studio":
            self.fields["name"] = forms.CharField(max_length=100, widget=forms.TextInput(attrs={"autocomplete": "name"}))
            self.fields["message"] = forms.CharField(label="Project brief", max_length=2000, widget=forms.Textarea(attrs={"rows": 6}), help_text="Up to 2,000 characters.")
            self.order_fields(["name", "email", "message"])
