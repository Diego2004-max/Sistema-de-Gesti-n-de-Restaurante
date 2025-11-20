from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order, Payment, OrderStatus


@receiver(post_save, sender=Order)
def generar_pago(sender, instance, created, **kwargs):
    """Genera un pago cuando la orden cambia a pagado."""
    if instance.status == OrderStatus.PAID:
        Payment.objects.get_or_create(
            order=instance,
            defaults={"amount": instance.total}
        )
