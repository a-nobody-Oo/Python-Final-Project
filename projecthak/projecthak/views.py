from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')


def login_page(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/dashboard/')

    return render(request, 'login.html')


def logout_page(request):
    logout(request)
    return redirect('/login')


def about(request):
    return render(request, 'about.html')


def products(request):
    return render(request, 'products.html')


def customers(request):
    return render(request, 'customers.html')


def reports(request):
    return render(request, 'reports.html')
@login_required(login_url='/login/')
def dashboard(request):
    return render(request, 'dashboard.html')

def add_product(request):
    return render(request, 'add_product.html')


def edit_product(request, id):
    return render(request, 'edit_product.html', {'id': id})