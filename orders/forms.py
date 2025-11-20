from django import forms
from menu.models import Dish


class AddToCartForm(forms.Form):
    dish = forms.ModelChoiceField(queryset=Dish.objects.all())
    quantity = forms.IntegerField(min_value=1, initial=1)
