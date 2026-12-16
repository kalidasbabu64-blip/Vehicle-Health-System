
from django import forms
from .models import Reminder


class ReminderForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if user is not None:
            self.fields['vehicle'].queryset = user.vehicles.all()

    class Meta:
        model = Reminder

        fields = [
            'vehicle',
            'reminder_type',
            'title',
            'description',
            'reminder_date',
        ]

        widgets = {
            'reminder_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

        labels = {
            'vehicle': 'Select Vehicle',
            'reminder_type': 'Reminder Type',
            'title': 'Reminder Title',
            'description': 'Description',
            'reminder_date': 'Reminder Date',
        }
