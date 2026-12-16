
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Service
from django.shortcuts import get_object_or_404
from reminders.models import Reminder

from .forms import ServiceForm


@login_required(login_url='login')
def add_service(request):

    if request.method == 'POST':

        form = ServiceForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():

            service = form.save(commit=False)
            service.save()

            # Automatic Service Reminder
            if service.next_service_date:

                Reminder.objects.update_or_create(
                    service=service,
                    defaults={
                        'user': request.user,
                        'vehicle': service.vehicle,
                        'reminder_type': 'Service',
                        'title': 'Upcoming Service Reminder',
                        'description': (
                            f"Your vehicle {service.vehicle.vehicle_number} "
                            f"is due for service."
                        ),
                        'reminder_date': service.next_service_date,
                        'status': 'Pending',
                    }
                )

            return redirect('service_list')

    else:
        form = ServiceForm(user=request.user)

    return render(
        request,
        'services/add_service.html',
        {'form': form}
    )


@login_required(login_url='login')
def service_list(request):

    services = Service.objects.filter(
        vehicle__owner=request.user
    ).select_related('vehicle').order_by('-service_date')

    return render(
        request,
        'services/service_list.html',
        {'services': services}
    )


@login_required(login_url='login')
def edit_service(request, service_id):

    service = get_object_or_404(
        Service,
        id=service_id,
        vehicle__owner=request.user
    )

    if request.method == 'POST':

        form = ServiceForm(
            request.POST,
            instance=service,
            user=request.user
        )

        if form.is_valid():

            service = form.save()

            # Update Automatic Service Reminder
            if service.next_service_date:

                Reminder.objects.update_or_create(
                    service=service,
                    defaults={
                        'user': request.user,
                        'vehicle': service.vehicle,
                        'reminder_type': 'Service',
                        'title': 'Upcoming Service Reminder',
                        'description': (
                            f"Your vehicle {service.vehicle.vehicle_number} "
                            f"is due for service."
                        ),
                        'reminder_date': service.next_service_date,
                        'status': 'Pending',
                    }
                )

            else:
                Reminder.objects.filter(
                    service=service
                ).delete()

            return redirect('service_list')

    else:

        form = ServiceForm(
            instance=service,
            user=request.user
        )

    return render(
        request,
        'services/edit_service.html',
        {'form': form}
    )
    
@login_required(login_url='login')
def delete_service(request, service_id):

    service = get_object_or_404(
        Service,
        id=service_id,
        vehicle__owner=request.user
    )

    if request.method == 'POST':
        service.delete()
        return redirect('service_list')

    return render(
        request,
        'services/delete_service.html',
        {'service': service}
    )