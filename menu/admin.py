from django.contrib import admin
from .models import Dish, Ingredient

@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ("name", "quantity", "unit")
    search_fields = ("name",)

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ("name", "price")
    search_fields = ("name", "description")
    filter_horizontal = ("ingredients",)
