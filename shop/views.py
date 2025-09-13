from django.shortcuts import render , redirect
from .models import Product , Category
from django.contrib.auth import authenticate , login , logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .forms import SignUpForm
# Create your views here.
def index(request):
    all_product=Product.objects.all()
    return render(request,'shop/index.html',{'all_products':all_product})
def about(request):
    return render(request,'shop/about.html')
def login_user(request):
    if request.method=="POST":
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,'وارد شدید')
            return redirect('index')
        else:
            messages.error(request,'نام کاربری یا رمز ورود اشتباهه')
            return render(request,'shop/login.html')
    else:
        return render(request,'shop/login.html')
def logout_user(request):
    logout(request)
    messages.success(request,'شما خارج شدید')
    return redirect('index')
def signup_user(request):
    form = SignUpForm()
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password1 = form.cleaned_data['password1']
            user = authenticate(request, username=username, password=password1)
            if user is not None:
                login(request, user)
                messages.success(request, 'ثبت نام شدید')
                return redirect('index')
            else:
                messages.error(request, 'خطا در تایید کاربر پس از ثبت نام')
                return render(request, 'shop/signup.html', {'form': form})
        else:
            messages.error(request, 'ثبت نام نشدید')
            return render(request, 'shop/signup.html', {'form': form})
    else:
        return render(request, 'shop/signup.html', {'form': form})
def product(request,pk):
    return render(request,'shop/product.html',{'product':Product.objects.get(pk=pk)})
def category(request, cat):
    cat = cat.replace("-", " ").strip()
    try:
        category = Category.objects.get(name=cat)
        products = Product.objects.filter(category=category)
        return render(request, 'shop/category.html', {'category': category, 'products': products})
    except Category.DoesNotExist:
        messages.error(request, "دسته بندی مورد نظر پیدا نشد.")
        return redirect('index')
    except Exception as e:
        print("Error:", e)
        messages.error(request, "خطایی پیش آمده.")
        return redirect('index')


