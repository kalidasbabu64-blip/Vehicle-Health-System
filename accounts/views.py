
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Count
from django.db.models.functions import TruncMonth
from datetime import timedelta

from .forms import RegisterForm
from reminders.models import Reminder
from vehicles.models import Vehicle
from services.models import Service


# REGISTER
def register_view(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# LOGIN
def login_view(request):

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


# LOGOUT
def logout_view(request):

    if request.method == "POST":
        logout(request)
        return redirect('login')

    return redirect('home')


# DASHBOARD
@login_required(login_url='login')
def home_view(request):

    today = timezone.localdate()
    next_thirty_days = today + timedelta(days=30)

    # USER VEHICLES
    user_vehicles = Vehicle.objects.filter(
        owner=request.user
    )

    # USER SERVICES
    user_services = Service.objects.filter(
        vehicle__owner=request.user
    )

    # USER REMINDERS
    user_reminders = Reminder.objects.filter(
        user=request.user
    )

    # 1. OVERVIEW CARDS

    total_vehicles = user_vehicles.count()

    total_services = user_services.count()

    pending_reminders = user_reminders.filter(
        status='Pending'
    ).count()

    completed_reminders = user_reminders.filter(
        status='Completed'
    ).count()

    # 2. MONTHLY SERVICE ANALYTICS
    # Last 6 months

    month_starts = []

    year = today.year
    month = today.month

    for i in range(5, -1, -1):

        current_month = month - i
        current_year = year

        while current_month <= 0:
            current_month += 12
            current_year -= 1

        month_starts.append(
            today.replace(
                year=current_year,
                month=current_month,
                day=1
            )
        )

    monthly_results = (
        user_services
        .filter(service_date__gte=month_starts[0])
        .annotate(month=TruncMonth('service_date'))
        .values('month')
        .annotate(total=Count('id'))
        .order_by('month')
    )

    monthly_data = {}

    for item in monthly_results:

        service_month = item['month']

        month_key = (
            service_month.year,
            service_month.month
        )

        monthly_data[month_key] = item['total']

    service_chart_labels = [
        date.strftime('%b %Y')
        for date in month_starts
    ]

    service_chart_data = [
        monthly_data.get(
            (date.year, date.month),
            0
        )
        for date in month_starts
    ]

    # 3. RECENT 5 SERVICE ACTIVITIES

    recent_services = (
        user_services
        .select_related('vehicle')
        .order_by('-service_date', '-created_at')[:5]
    )

    # 4. UPCOMING 5 REMINDERS

    upcoming_reminders = (
        user_reminders
        .filter(
            reminder_date__gte=today,
            status='Pending'
        )
        .select_related('vehicle')
        .order_by('reminder_date')[:5]
    )

    # 5. DOCUMENT EXPIRY

    insurance_expiring = user_vehicles.filter(
        insurance_expiry_date__gte=today,
        insurance_expiry_date__lte=next_thirty_days
    ).count()

    pollution_expiring = user_vehicles.filter(
        pollution_expiry_date__gte=today,
        pollution_expiry_date__lte=next_thirty_days
    ).count()

    expired_insurance = user_vehicles.filter(
        insurance_expiry_date__lt=today
    ).count()

    expired_pollution = user_vehicles.filter(
        pollution_expiry_date__lt=today
    ).count()

    # DASHBOARD CONTEXT

    context = {

        # Overview
        'total_vehicles': total_vehicles,
        'total_services': total_services,
        'pending_reminders': pending_reminders,
        'completed_reminders': completed_reminders,

        # Monthly Analytics
        'service_chart_labels': service_chart_labels,
        'service_chart_data': service_chart_data,

        # Recent Services
        'recent_services': recent_services,

        # Upcoming Reminders
        'upcoming_reminders': upcoming_reminders,

        # Document Expiry
        'insurance_expiring': insurance_expiring,
        'pollution_expiring': pollution_expiring,
        'expired_insurance': expired_insurance,
        'expired_pollution': expired_pollution,
    }

    return render(
        request,
        'accounts/home.html',
        context
    )
