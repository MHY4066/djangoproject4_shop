from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms

class SignUpForm(UserCreationForm):
    first_name=forms.CharField(
        label='',
        max_length=50,
        widget=forms.TextInput(attrs={'class':'forms-control','placeholder':'نام خود رو وارد کنید'})
    )
    last_name=forms.CharField(
        label='',
        max_length=50,
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'فامیلی خود را بنویسید'})
    )
    email=forms.EmailField(
        label='',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'ایمیل خود را بنویسید'})
    )
    password1=forms.CharField(label='',widget=forms.PasswordInput(attrs={'class':'form-control','name':'password1','type':'password','placeholder':'رمز خود را وارد کنید'})
    )
    password2=forms.CharField(label='',widget=forms.PasswordInput(attrs={'class':'form-control','name':'password2','type':'password','placeholder':'رمز خود را وارد کنید'})
    )
    class Meta:
        model=User
        fields=['username','first_name','last_name','email','password1','password2']
    