from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField()
    name = forms.CharField(max_length=150, required=False)
    role = forms.ChoiceField(choices=User.Roles.choices, initial=User.Roles.USER)

    class Meta:
        model = User
        fields = ('username', 'email', 'name', 'role', 'password1', 'password2')

class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Username or Email')
