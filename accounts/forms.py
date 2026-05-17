from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):

    class Meta:
        model = User

        fields = (
            'username',
            'email',
            'role',
            'profile_image',
            'bio',
            'phone',
            'country',
            'password1',
            'password2',
        )