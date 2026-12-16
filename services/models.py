
from django.db import models
from vehicles.models import Vehicle


class Service(models.Model):

    SERVICE_CHOICES = [
        ('General Service', 'General Service'),
        ('Oil Change', 'Oil Change'),
        ('Engine Repair', 'Engine Repair'),
        ('Brake Service', 'Brake Service'),
        ('Tyre Change', 'Tyre Change'),
        ('Other', 'Other'),
    ]

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name='services'
    )

    service_type = models.CharField(
        max_length=100,
        choices=SERVICE_CHOICES
    )

    service_center = models.CharField(
        max_length=200
    )

    service_date = models.DateField()

    odometer_reading = models.PositiveIntegerField()

    description = models.TextField(
        blank=True
    )

    cost = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    next_service_date = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.vehicle.vehicle_number} - {self.service_type}"
