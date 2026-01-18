from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email']
        help_texts = {
            'username': '',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Add Tailwind classes and Placeholders
        for field_name, field in self.fields.items():
            field.help_text = None  # Aggressively clear help text
            placeholders = {
                'username': 'Username',
                'email': 'Email Address',
                'password1': 'Password',
                'password2': 'Confirm Password'
            }
            field.widget.attrs.update({
                'placeholder': placeholders.get(field_name, field.label),
                'class': 'appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-md focus:outline-none focus:ring-blue-500 focus:border-blue-500 focus:z-10 sm:text-sm'
            })
