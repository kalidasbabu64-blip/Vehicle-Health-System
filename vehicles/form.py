
from django import forms
from .models import Vehicle


class VehicleForm(forms.ModelForm):

    class Meta:
        model = Vehicle

        fields = [
            'vehicle_number',
            'brand',
            'model',
            'manufacturing_year',
            'fuel_type',
            'registration_date',
            'insurance_expiry_date',
            'pollution_expiry_date',
            'current_odometer',
        ]

        widgets = {
            'registration_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'insurance_expiry_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'pollution_expiry_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

        labels = {
            'vehicle_number': 'Vehicle Number',
            'brand': 'Vehicle Brand',
            'model': 'Vehicle Model',
            'manufacturing_year': 'Manufacturing Year',
            'fuel_type': 'Fuel Type',
            'registration_date': 'Registration Date',
            'insurance_expiry_date': 'Insurance Expiry Date',
            'pollution_expiry_date': 'Pollution Certificate Expiry Date',
            'current_odometer': 'Current Odometer (KM)',
        }
