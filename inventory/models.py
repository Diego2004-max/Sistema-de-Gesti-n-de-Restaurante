from django.db import models
from menu.models import Ingredient

class InventoryItem(models.Model):
    ingredient = models.OneToOneField(Ingredient, on_delete=models.CASCADE)
    stock = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    def __str__(self): return f"{self.ingredient.name} - {self.stock}"

class StockMovement(models.Model):
    INVENTORY_IN="in"; INVENTORY_OUT="out"
    TYPES = [(INVENTORY_IN,"Entrada"), (INVENTORY_OUT,"Salida")]
    item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE, related_name="movements")
    movement_type = models.CharField(max_length=3, choices=TYPES)
    quantity = models.DecimalField(max_digits=12, decimal_places=2)
    note = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
