
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Reminder
from .forms import ReminderForm
from django.utils import timezone
from datetime import timedelta
from .utils import send_reminder_email


@login_required(login_url='login')
def add_reminder(request):

    if request.method == 'POST':

        form = ReminderForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():

            reminder = form.save(commit=False)
            reminder.user = request.user
            reminder.save()

            # Send Reminder Email
            send_reminder_email(reminder)

            return redirect('reminder_list')

    else:

        form = ReminderForm(user=request.user)

    return render(
        request,
        'reminders/add_reminder.html',
        {'form': form}
    )





@login_required(login_url='login')
def reminder_list(request):

    today = timezone.localdate()
    next_seven_days = today + timedelta(days=7)

    reminders = Reminder.objects.filter(
        user=request.user
    ).select_related('vehicle').order_by('reminder_date')

    filter_type = request.GET.get('filter')

    if filter_type == 'today':

        reminders = reminders.filter(
            reminder_date=today,
            status='Pending'
        )

    elif filter_type == 'upcoming':

        reminders = reminders.filter(
            reminder_date__gt=today,
            reminder_date__lte=next_seven_days,
            status='Pending'
        )

    elif filter_type == 'overdue':

        reminders = reminders.filter(
            reminder_date__lt=today,
            status='Pending'
        )

    elif filter_type == 'completed':

        reminders = reminders.filter(
            status='Completed'
        )

    context = {
        'reminders': reminders,
        'filter_type': filter_type,
    }

    return render(
        request,
        'reminders/reminder_list.html',
        context
    )

@login_required(login_url='login')
def complete_reminder(request, reminder_id):

    reminder = get_object_or_404(
        Reminder,
        id=reminder_id,
        user=request.user
    )

    if request.method == 'POST':

        reminder.status = 'Completed'

        reminder.save(update_fields=['status'])

    return redirect('reminder_list')

@login_required(login_url='login')
def edit_reminder(request, reminder_id):

    reminder = get_object_or_404(
        Reminder,
        id=reminder_id,
        user=request.user
    )

    if request.method == 'POST':

        form = ReminderForm(
            request.POST,
            instance=reminder,
            user=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('reminder_list')

    else:

        form = ReminderForm(
            instance=reminder,
            user=request.user
        )

    return render(
        request,
        'reminders/edit_reminder.html',
        {'form': form, 'reminder': reminder}
    )

@login_required(login_url='login')
def delete_reminder(request, reminder_id):

    reminder = get_object_or_404(
        Reminder,
        id=reminder_id,
        user=request.user
    )

    if request.method == 'POST':
        reminder.delete()
        return redirect('reminder_list')

    return render(
        request,
        'reminders/delete_reminder.html',
        {'reminder': reminder}
    )