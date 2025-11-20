from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class InventoryItem(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.FloatField(default=0)
    unit = models.CharField(max_length=20, default="unidades")

    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit})"


class StockMovement(models.Model):
    MOV_TYPES = (
        ("entrada", "Entrada"),
        ("salida", "Salida"),
    )

    item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE)
    movement_type = models.CharField(max_length=10, choices=MOV_TYPES)
    quantity = models.FloatField()
    date = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.movement_type} {self.quantity} {self.item.name}"

    def save(self, *args, **kwargs):
        """Ajusta el stock cuando se guarda un movimiento."""
        super().save(*args, **kwargs)

        if self.movement_type == "entrada":
            self.item.quantity += self.quantity
        else:
            self.item.quantity -= self.quantity

        self.item.save()
