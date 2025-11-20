from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("", views.orders_home, name="home"),
    path("add/", views.add_to_cart, name="add"),
    path("checkout/", views.checkout, name="checkout"),
    path("history/", views.order_history, name="history"),
]
