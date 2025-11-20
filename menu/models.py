from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length=100, unique=True)
    quantity = models.FloatField(default=0)
    unit = models.CharField(max_length=20, default="kg")  # o g, L, etc.

    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit})"


class Dish(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    ingredients = models.ManyToManyField(Ingredient, blank=True)

    def __str__(self):
        return self.name
