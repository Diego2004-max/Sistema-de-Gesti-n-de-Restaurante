from django.db import models
from django.conf import settings
from menu.models import Dish

User = settings.AUTH_USER_MODEL


class OrderStatus(models.TextChoices):
    PENDING = "PENDIENTE", "Pendiente"
    PAID = "PAGADO", "Pagado"
    DELIVERED = "ENTREGADO", "Entregado"
    CANCELED = "CANCELADO", "Cancelado"


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=OrderStatus.choices, default=OrderStatus.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total(self):
        total = self.items.aggregate(total=models.Sum(models.F("quantity") * models.F("dish__price")))
        return total["total"] or 0

    def __str__(self):
        return f"Orden #{self.id} - {self.user}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.quantity * self.dish.price

    def __str__(self):
        return f"{self.quantity} x {self.dish.name}"


# MODELO DE PAGO (SIMULADO)
class Payment(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="payment")
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    method = models.CharField(max_length=20, default="Tarjeta")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pago Orden #{self.order.id} - {self.amount}"
