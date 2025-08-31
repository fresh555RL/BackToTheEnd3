from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class LoginForm(forms.Form):
    login = forms.CharField(label="Логин", max_length=15)
    password = forms.CharField(label="Пароль", max_length=21)

class RegistFrom(UserCreationForm):
    username = forms.CharField(label="Логин", max_length=150 )
    email = forms.EmailField(required=False)
    password1 = forms.CharField(label="Пароль", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Подтверждение пароля", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
