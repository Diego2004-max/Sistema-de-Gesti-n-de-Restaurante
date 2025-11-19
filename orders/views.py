from django.shortcuts import render

def orders_home(request):
    return render(request, "orders/home.html")

def cart_view(request):
    return render(request, "orders/cart.html")
