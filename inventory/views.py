from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import InventoryItem, StockMovement
from .forms import InventoryItemForm, StockMovementForm


@login_required
def inventory_home(request):
    items = InventoryItem.objects.all()
    return render(request, "inventory/home.html", {"items": items})


@login_required
def inventory_add_item(request):
    if request.method == "POST":
        form = InventoryItemForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Artículo agregado al inventario.")
            return redirect("inventory:home")
    else:
        form = InventoryItemForm()
    return render(request, "inventory/add_item.html", {"form": form})


@login_required
def inventory_movement(request):
    if request.method == "POST":
        form = StockMovementForm(request.POST)
        if form.is_valid():
            movement = form.save(commit=False)
            movement.user = request.user
            movement.save()
            messages.success(request, "Movimiento registrado correctamente.")
            return redirect("inventory:home")
    else:
        form = StockMovementForm()
    return render(request, "inventory/movement.html", {"form": form})
