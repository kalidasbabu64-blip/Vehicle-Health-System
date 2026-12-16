
from django.core.mail import send_mail
from django.conf import settings


def send_reminder_email(reminder):

    user_email = reminder.user.email

    if not user_email:
        return False

    subject = reminder.title

    message = (
        f"Hello {reminder.user.first_name},\n\n"
        f"This is a reminder from Vehicle Health System.\n\n"
        f"Vehicle Number: {reminder.vehicle.vehicle_number}\n"
        f"Reminder Type: {reminder.get_reminder_type_display()}\n"
        f"Reminder Date: {reminder.reminder_date}\n"
        f"Description: {reminder.description}\n\n"
        f"Please take the necessary action.\n\n"
        f"Thank you,\n"
        f"Vehicle Health System"
    )

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user_email],
        fail_silently=False,
    )

    return True
