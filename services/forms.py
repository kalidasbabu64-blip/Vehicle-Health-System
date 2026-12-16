
from django import forms
from .models import Service


class ServiceForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):

        user = kwargs.pop('user', None)

        super().__init__(*args, **kwargs)

        if user is not None:
            self.fields['vehicle'].queryset = user.vehicles.all()

    class Meta:

        model = Service

        fields = [
            'vehicle',
            'service_type',
            'service_center',
            'service_date',
            'odometer_reading',
            'description',
            'cost',
            'next_service_date',
        ]

        widgets = {
            'service_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'next_service_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

        labels = {
            'vehicle': 'Select Vehicle',
            'service_type': 'Service Type',
            'service_center': 'Service Center',
            'service_date': 'Service Date',
            'odometer_reading': 'Odometer Reading (KM)',
            'description': 'Service Description',
            'cost': 'Service Cost (₹)',
            'next_service_date': 'Next Service Date',
        }
