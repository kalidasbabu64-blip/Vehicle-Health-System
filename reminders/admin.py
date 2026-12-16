
from django.contrib import admin
from .models import Reminder


@admin.register(Reminder)
class ReminderAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'user',
        'vehicle',
        'reminder_type',
        'reminder_date',
        'status',
        'created_at',
    )

    list_filter = (
        'reminder_type',
        'status',
        'reminder_date',
    )

    search_fields = (
        'title',
        'vehicle__vehicle_number',
        'user__username',
    )

    ordering = ('reminder_date',)
