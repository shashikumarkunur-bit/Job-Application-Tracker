from django import forms

from .models import JobApplication


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = (
            'company',
            'position',
            'location',
            'applied_on',
            'status',
            'job_url',
            'salary',
            'notes',
        )
        widgets = {
            'company': forms.TextInput(attrs={'placeholder': 'e.g. Acme Inc.'}),
            'position': forms.TextInput(attrs={'placeholder': 'e.g. Product Designer'}),
            'location': forms.TextInput(attrs={'placeholder': 'e.g. Remote or New York'}),
            'applied_on': forms.DateInput(attrs={'type': 'date'}),
            'job_url': forms.URLInput(attrs={'placeholder': 'https://'}),
            'salary': forms.TextInput(attrs={'placeholder': 'e.g. $90k–$110k'}),
            'notes': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Interview notes, contacts, or reminders'}),
        }
