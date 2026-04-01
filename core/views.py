from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models
from .models import Product

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('search')
    else:
        form = UserCreationForm()
    return render(request, 'core/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('search')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'core/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def search_view(request):
    products = []
    search_query = ''
    
    if request.method == 'POST':
        search_query = request.POST.get('search', '')
        if search_query:
            products = Product.objects.filter(
                models.Q(name__icontains=search_query) |
                models.Q(description__icontains=search_query)
            )
        else:
            products = Product.objects.all()
    else:
        products = Product.objects.all()
    
    return render(request, 'core/search.html', {
        'products': products,
        'search_query': search_query
    })