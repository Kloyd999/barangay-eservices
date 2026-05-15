from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from complaints.models import Complaint
from services.models import ServiceRequest
from residents.models import Resident
# Create your views here.

@login_required
def dashboard(request):
    username = request.user.username
    role = request.user.role

    context = {
        'username': username,
        'role': role,
    }
    
    # Add statistics for admin/staff
    if role in ['admin', 'staff']:
        context['total_residents'] = Resident.objects.count()
        context['total_complaints'] = Complaint.objects.exclude(status='resolved').count()
        context['total_services'] = ServiceRequest.objects.exclude(status='completed').count()
        context['pending_services'] = ServiceRequest.objects.filter(status='pending').count()
    
    # Add counts for residents
    if role == 'resident':
        try:
            resident = request.user.resident
            context['complaint_count'] = Complaint.objects.filter(complainant=resident).count()
            context['request_count'] = ServiceRequest.objects.filter(resident=resident).count()
        except Resident.DoesNotExist:
            context['complaint_count'] = 0
            context['request_count'] = 0
    
    return render(request, 'dashboard.html', context)