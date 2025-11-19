from django.contrib import admin
from .models import Dish, Ingredient, DishIngredient

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ("name","price","is_active")
    search_fields = ("name",)
    list_filter = ("is_active",)

admin.site.register(Ingredient)
admin.site.register(DishIngredient)
