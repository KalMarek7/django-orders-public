from django import forms
from django.contrib.auth.forms import AuthenticationForm


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": "w-full border rounded p-2 focus:outline-none focus:ring-[#A53860] focus:ring-2 mt-2 dark:bg-[#670D2F] dark:text-white border-[#A53860]"
            }
        )
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "mb-8 w-full border rounded p-2 focus:outline-none focus:ring-[#A53860] focus:ring-2 mt-2 dark:bg-[#670D2F] dark:text-white border-[#A53860]"
            }
        )
    )
