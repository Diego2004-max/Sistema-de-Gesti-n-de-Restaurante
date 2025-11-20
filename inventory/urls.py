from django.urls import path
from . import views

app_name = "inventory"

urlpatterns = [
    path("", views.inventory_home, name="home"),
    path("add/", views.inventory_add_item, name="add_item"),
    path("movement/", views.inventory_movement, name="movement"),
]
