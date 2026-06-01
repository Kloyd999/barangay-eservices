from django import forms
from .models import Complaint


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['respondent_name', 'complaint_details']
        widgets = {
            'complaint_details': forms.Textarea(attrs={'rows': 4}),
        }


class DenyComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['denial_reason']
        widgets = {
            'denial_reason': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter the reason for denying this complaint...'}),
        }
