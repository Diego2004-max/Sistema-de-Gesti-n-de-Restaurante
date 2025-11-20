from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from menu.models import Dish
from .models import Order, OrderItem, OrderStatus
from .forms import AddToCartForm
from django.contrib import messages


@login_required
def orders_home(request):
    order = Order.objects.filter(user=request.user, status=OrderStatus.PENDING).first()
    return render(request, "orders/home.html", {"order": order})


@login_required
def add_to_cart(request):
    if request.method == "POST":
        form = AddToCartForm(request.POST)
        if form.is_valid():
            dish = form.cleaned_data["dish"]
            quantity = form.cleaned_data["quantity"]

            order, created = Order.objects.get_or_create(
                user=request.user, status=OrderStatus.PENDING
            )

            item, created = OrderItem.objects.get_or_create(order=order, dish=dish)
            item.quantity += quantity
            item.save()

            messages.success(request, "Producto agregado al carrito.")
            return redirect("orders:home")

    return redirect("menu:list")


@login_required
def checkout(request):
    order = get_object_or_404(Order, user=request.user, status=OrderStatus.PENDING)

    if request.method == "POST":
        order.status = OrderStatus.PAID
        order.save()
        messages.success(request, "Pago realizado exitosamente.")
        return redirect("orders:history")

    return render(request, "orders/checkout.html", {"order": order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).exclude(status=OrderStatus.PENDING)
    return render(request, "orders/history.html", {"orders": orders})
