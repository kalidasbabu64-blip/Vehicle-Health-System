
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .form import VehicleForm
from .models import Vehicle
from reminders.models import Reminder


def update_vehicle_reminders(vehicle):

    # Insurance Expiry Reminder
    if vehicle.insurance_expiry_date:

        Reminder.objects.update_or_create(
            user=vehicle.owner,
            vehicle=vehicle,
            reminder_type='Insurance',
            title='Insurance Expiry Reminder',
            defaults={
                'description': (
                    f"Insurance for vehicle "
                    f"{vehicle.vehicle_number} is expiring soon."
                ),
                'reminder_date': vehicle.insurance_expiry_date,
                'status': 'Pending',
                'service': None,
            }
        )

    else:
        Reminder.objects.filter(
            user=vehicle.owner,
            vehicle=vehicle,
            reminder_type='Insurance',
            title='Insurance Expiry Reminder'
        ).delete()

    # Pollution Certificate Expiry Reminder
    if vehicle.pollution_expiry_date:

        Reminder.objects.update_or_create(
            user=vehicle.owner,
            vehicle=vehicle,
            reminder_type='Pollution',
            title='Pollution Certificate Expiry Reminder',
            defaults={
                'description': (
                    f"Pollution certificate for vehicle "
                    f"{vehicle.vehicle_number} is expiring soon."
                ),
                'reminder_date': vehicle.pollution_expiry_date,
                'status': 'Pending',
                'service': None,
            }
        )

    else:
        Reminder.objects.filter(
            user=vehicle.owner,
            vehicle=vehicle,
            reminder_type='Pollution',
            title='Pollution Certificate Expiry Reminder'
        ).delete()


@login_required(login_url='login')
def add_vehicle(request):

    if request.method == 'POST':

        form = VehicleForm(request.POST)

        if form.is_valid():

            vehicle = form.save(commit=False)
            vehicle.owner = request.user
            vehicle.save()

            update_vehicle_reminders(vehicle)

            return redirect('vehicle_list')

    else:
        form = VehicleForm()

    return render(request, 'vehicles/add_vehicle.html', {
        'form': form
    })


@login_required(login_url='login')
def vehicle_list(request):

    vehicles = Vehicle.objects.filter(
        owner=request.user
    )

    return render(
        request,
        'vehicles/vehicle_list.html',
        {'vehicles': vehicles}
    )


@login_required(login_url='login')
def edit_vehicle(request, vehicle_id):

    vehicle = get_object_or_404(
        Vehicle,
        id=vehicle_id,
        owner=request.user
    )

    if request.method == 'POST':

        form = VehicleForm(
            request.POST,
            instance=vehicle
        )

        if form.is_valid():

            vehicle = form.save()

            update_vehicle_reminders(vehicle)

            return redirect('vehicle_list')

    else:
        form = VehicleForm(instance=vehicle)

    return render(
        request,
        'vehicles/edit_vehicle.html',
        {'form': form}
    )


@login_required(login_url='login')
def delete_vehicle(request, vehicle_id):

    vehicle = get_object_or_404(
        Vehicle,
        id=vehicle_id,
        owner=request.user
    )

    if request.method == 'POST':
        vehicle.delete()
        return redirect('vehicle_list')

    return render(
        request,
        'vehicles/delete_vehicle.html',
        {'vehicle': vehicle}
    )
