from django import forms
from django.core.validators import validate_email
from django.contrib.auth.models import User
from django.db.models import Q

class LoginForm(forms.Form):

    username = forms.CharField(max_length=150, required=True, label='Username')
    password = forms.CharField(widget=forms.PasswordInput, required=True, label='Password')
    

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')
        
        if not username or not password:
            raise forms.ValidationError("Both fields are required.")
        
        return cleaned_data

class SignUpForm(forms.Form):

    username = forms.CharField(max_length=150, required=True, label='Username',widget=forms.TextInput(attrs={'placeholder': 'نام کاربری','autocomplete': 'username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'رمز عبور'}), required=True, label='Password')
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"تایید رمز عبور"}), required=True, label='Confirm Password')
    email = forms.EmailField(required=True, label='Email',validators=[validate_email],widget=forms.EmailInput(attrs={'placeholder': 'ایمیل'}))
    
    def clean(self):

        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')
        if password != password2:
            raise forms.ValidationError("رمز عبور و تایید رمز عبور مطابقت ندارند.")
        email = cleaned_data.get('email')
        exists_username = User.objects.filter(username=username).exists()
        exists_email = User.objects.filter(email=email).exists()

        if exists_username:
            raise forms.ValidationError("این نام کاربری قبلا ثبت شده است.")
        
        if exists_email:
            raise forms.ValidationError("این ایمیل قبلا ثبت شده است.")
        
        if not username or not password or not email:
            raise forms.ValidationError("All fields are required.")
        
        return cleaned_data