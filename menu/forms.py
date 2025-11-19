from django import forms
from .models import Dish, Ingredient, DishIngredient

class DishForm(forms.ModelForm):
    class Meta:
        model = Dish
        fields = ["name","description","price","is_active"]

class IngredientForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ["name","unit"]

class DishIngredientForm(forms.ModelForm):
    class Meta:
        model = DishIngredient
        fields = ["dish","ingredient","quantity"]
