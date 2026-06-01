from django import forms
from .models import ServiceRequest


class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['service_type', 'purpose']
        widgets = {
            'purpose': forms.Textarea(attrs={'rows': 4}),
        }


class DenyServiceForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['denial_reason']
        widgets = {
            'denial_reason': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter the reason for denying this service request...'}),
        }
