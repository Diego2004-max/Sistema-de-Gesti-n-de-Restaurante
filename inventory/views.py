from django.shortcuts import render

def inventory_home(request):
    return render(request, "inventory/home.html")
