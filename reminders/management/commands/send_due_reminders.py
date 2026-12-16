
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta

from reminders.models import Reminder
from reminders.utils import send_reminder_email


class Command(BaseCommand):

    help = 'Send emails for upcoming reminders'

    def handle(self, *args, **kwargs):

        today = timezone.localdate()
        next_seven_days = today + timedelta(days=7)

        reminders = Reminder.objects.filter(
            reminder_date__gte=today,
            reminder_date__lte=next_seven_days,
            status='Pending',
            email_sent=False
        ).select_related(
            'user',
            'vehicle'
        )

        sent_count = 0

        for reminder in reminders:

            result = send_reminder_email(reminder)

            if result:
                reminder.email_sent = True
                reminder.save(update_fields=['email_sent'])
                sent_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'{sent_count} reminder emails sent successfully.'
            )
        )
