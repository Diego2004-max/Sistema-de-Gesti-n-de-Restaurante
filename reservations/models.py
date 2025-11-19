from django.db import models
from django.conf import settings

class Table(models.Model):
    number = models.PositiveIntegerField(unique=True)
    capacity = models.PositiveIntegerField(default=2)
    def __str__(self): return f"Mesa {self.number} ({self.capacity})"

class Reservation(models.Model):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    table = models.ForeignKey(Table, on_delete=models.PROTECT)
    start = models.DateTimeField()
    end = models.DateTimeField()
    notes = models.CharField(max_length=255, blank=True)
    confirmed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-start"]
