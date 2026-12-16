
from django.db import models
from django.conf import settings


class Vehicle(models.Model):

    FUEL_CHOICES = [
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('Electric', 'Electric'),
        ('Hybrid', 'Hybrid'),
        ('CNG', 'CNG'),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='vehicles'
    )

    vehicle_number = models.CharField(
        max_length=20,
        unique=True
    )

    brand = models.CharField(max_length=100)

    model = models.CharField(max_length=100)

    manufacturing_year = models.PositiveIntegerField()

    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_CHOICES
    )

    registration_date = models.DateField()
    insurance_expiry_date = models.DateField(
        null=True,
        blank=True
    )

    pollution_expiry_date = models.DateField(
        null=True,
        blank=True
    )

    current_odometer = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.vehicle_number} - {self.brand} {self.model}"
