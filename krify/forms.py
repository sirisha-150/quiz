
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Product



# class SignUpForm(UserCreationForm):
#     email = forms.EmailField(
#         required=True,
#         widget=forms.EmailInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Enter your email'
#         })
#     )

#     class Meta:
#         model = User
#         fields = ['username', 'email', 'password1', 'password2']
#         widgets = {
#             'username': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Choose a username'
#             }),
#             'password1': forms.PasswordInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter password'
#             }),
#             'password2': forms.PasswordInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Confirm password'
#             }),
#         }

#     def clean_email(self):
#         email = self.cleaned_data.get('email')
#         if User.objects.filter(email__iexact=email).exists():
#             raise forms.ValidationError('This email is already in use.')
#         return email


# class SignInForm(AuthenticationForm):
#     username = forms.CharField(
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Enter username'
#         })
#     )
#     password = forms.CharField(
#         widget=forms.PasswordInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Enter password'
#         })
#     ) 

from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['product', 'quality', 'quantity']  