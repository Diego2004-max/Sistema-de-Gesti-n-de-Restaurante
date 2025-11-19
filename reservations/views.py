from django.shortcuts import render

def reservations_home(request):
    return render(request, "reservations/home.html")
