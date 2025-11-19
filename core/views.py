from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import login
from django.db.models import Sum, F
from django.db.models.functions import TruncMonth
from django.contrib import messages
from .forms import SignUpForm
from orders.models import Order, OrderItem, OrderStatus


# REGISTRO
def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Cuenta creada correctamente 🎉")
            return redirect("core:home")
        else:
            messages.error(request, "Corrige los errores del formulario.")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})


# DASHBOARD ADMIN
@login_required
def dashboard(request):
    if request.user.role != "Administrador":
        return redirect("core:home")

    sales_today = (
        Order.objects.filter(
            status__in=[OrderStatus.PAID, OrderStatus.DELIVERED],
            created_at__date=request.user.date_joined.date()
        ).aggregate(total=Sum("total"))["total"]
        or 0
    )
    return render(request, "core/dashboard.html", {"sales_today": sales_today})


# GRÁFICOS
@login_required
def chart_top_dishes(request):
    data = (
        OrderItem.objects.values(name=F("dish__name"))
        .annotate(q=Sum("quantity"))
        .order_by("-q")[:5]
    )
    labels = [d["name"] for d in data]
    values = [int(d["q"]) for d in data]
    return JsonResponse({"labels": labels, "datasets": [{"label": "Platos más vendidos", "data": values}]})


@login_required
def chart_monthly_income(request):
    data = (
        Order.objects.filter(status__in=[OrderStatus.PAID, OrderStatus.DELIVERED])
        .annotate(m=TruncMonth("created_at"))
        .values("m")
        .annotate(total=Sum("total"))
        .order_by("m")
    )
    labels = [d["m"].strftime("%Y-%m") for d in data]
    values = [float(d["total"]) for d in data]
    return JsonResponse({"labels": labels, "datasets": [{"label": "Ingresos mensuales", "data": values}]})


# HOME GENERAL
@login_required
def core_home(request):
    user = request.user
    if user.role == "Administrador":
        return redirect("core:dashboard")
    elif user.role == "Mesero":
        return redirect("orders:home")
    else:
        return render(request, "core/home.html", {"user": user})
