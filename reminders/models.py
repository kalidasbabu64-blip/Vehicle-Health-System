
from django.db import models
from django.conf import settings
from vehicles.models import Vehicle
from services.models import Service


class Reminder(models.Model):

    REMINDER_TYPES = [
        ('Service', 'Service Reminder'),
        ('Insurance', 'Insurance Reminder'),
        ('Pollution', 'Pollution Certificate'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reminders'
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name='reminders'
    )
    service = models.OneToOneField(
    Service,
    on_delete=models.CASCADE,
    null=True,
    blank=True,
    related_name='service_reminder'
)
    reminder_type = models.CharField(
        max_length=20,
        choices=REMINDER_TYPES
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    reminder_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )
    email_sent = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.vehicle.vehicle_number}"
