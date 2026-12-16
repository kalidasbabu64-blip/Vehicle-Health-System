
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta

from .forms import RegisterForm
from reminders.models import Reminder


def register_view(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):

    if request.method == "POST":
        logout(request)
        return redirect('login')

    return redirect('home')



@login_required(login_url='login')
def home_view(request):

    today = timezone.localdate()
    next_seven_days = today + timedelta(days=7)
    next_thirty_days = today + timedelta(days=30)

    user_reminders = Reminder.objects.filter(
        user=request.user
    )

    # Due Today
    due_today = user_reminders.filter(
        reminder_date=today,
        status='Pending'
    ).count()

    # Upcoming - Next 7 Days
    upcoming = user_reminders.filter(
        reminder_date__gt=today,
        reminder_date__lte=next_seven_days,
        status='Pending'
    ).count()

    # Overdue
    overdue = user_reminders.filter(
        reminder_date__lt=today,
        status='Pending'
    ).count()

    # Completed
    completed = user_reminders.filter(
        status='Completed'
    ).count()

    # Insurance Expiring Within 30 Days
    insurance_expiring = user_reminders.filter(
        reminder_type='Insurance',
        reminder_date__gte=today,
        reminder_date__lte=next_thirty_days,
        status='Pending'
    ).count()

    # PUC Expiring Within 30 Days
    pollution_expiring = user_reminders.filter(
        reminder_type='Pollution',
        reminder_date__gte=today,
        reminder_date__lte=next_thirty_days,
        status='Pending'
    ).count()

    context = {
        'due_today': due_today,
        'upcoming': upcoming,
        'overdue': overdue,
        'completed': completed,
        'insurance_expiring': insurance_expiring,
        'pollution_expiring': pollution_expiring,
    }

    return render(
        request,
        'accounts/home.html',
        context
    )
