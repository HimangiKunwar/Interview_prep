from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    email = forms.EmailField(label="Email", required=True)
    
    class Meta:
        model = User
        # Explicitly list all desired fields. Note the lowercase 'username'.
        fields = ['username', 'email']