from django import forms
from django.core.exceptions import ValidationError
from .models import Reservation

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ["table","start","end","notes"]

    def clean(self):
        cleaned = super().clean()
        table = cleaned.get("table"); start = cleaned.get("start"); end = cleaned.get("end")
        if start and end and start >= end:
            raise ValidationError("La hora de fin debe ser mayor que la de inicio.")
        if table and start and end:
            qs = Reservation.objects.filter(table=table, start__lt=end, end__gt=start)
            if self.instance.pk: qs = qs.exclude(pk=self.instance.pk)
            if qs.exists(): raise ValidationError("La mesa ya está reservada en ese horario.")
        return cleaned
