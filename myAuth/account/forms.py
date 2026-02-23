from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

INPUT_CLASS = "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:ring-blue-500 focus:border-blue-500"


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        "placeholder": "you@example.com",
    }))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # set consistent widgets and placeholders
        self.fields["username"].widget = forms.TextInput(attrs={
            "placeholder": "Choose a username",
        })
        self.fields["email"].widget = forms.EmailInput(attrs={
            "placeholder": "you@example.com",
        })
        self.fields["password1"].widget = forms.PasswordInput(attrs={
            "placeholder": "Create a password",
        })
        self.fields["password2"].widget = forms.PasswordInput(attrs={
            "placeholder": "Confirm password",
        })

        # Apply shared Tailwind input class to all fields
        for name, field in self.fields.items():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " " + INPUT_CLASS).strip()

        # Simplify help texts for a cleaner form
        self.fields["username"].label = "Username"
        self.fields["email"].label = "Email address"
        self.fields["password1"].label = "Password"
        self.fields["password2"].label = "Confirm Password"
        self.fields["password1"].help_text = None
        self.fields["password2"].help_text = None

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email