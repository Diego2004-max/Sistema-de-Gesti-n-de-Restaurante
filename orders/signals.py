# orders/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Payment, OrderStatus
from menu.models import DishIngredient
from inventory.models import InventoryItem, StockMovement

@receiver(post_save, sender=Payment)
def after_payment(sender, instance, created, **kwargs):
    if not created: return
    order = instance.order
    # Descontar inventario según receta
    for item in order.items.select_related("dish"):
        for di in DishIngredient.objects.filter(dish=item.dish).select_related("ingredient"):
            ii, _ = InventoryItem.objects.get_or_create(ingredient=di.ingredient)
            qty_out = di.quantity * item.quantity
            ii.stock = ii.stock - qty_out
            ii.save(update_fields=["stock"])
            StockMovement.objects.create(item=ii, movement_type=StockMovement.INVENTORY_OUT,
                                         quantity=qty_out, note=f"Pedido #{order.id}")
