from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User
from residents.models import Resident
# Create your views here.

def login_user(request):
    if request.method == 'GET':
        if request.user.is_authenticated:
            return redirect('core:dashboard')

        return render(request, 'login.html')
    else:
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('core:dashboard')
            else:
                return render(request, 'login.html', {'error': 'Invalid username or password'})
        except Exception as e:
            return render(request, 'login.html', {'error': 'Login failed. Please try again.'})

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        middle_name = request.POST.get('middle_name')
        last_name = request.POST.get('last_name')
        birth_date = request.POST.get('birth_date')
        gender = request.POST.get('gender')
        contact_number = request.POST.get('contact_number')
        purok = request.POST.get('purok')
        address = request.POST.get('address')
        civil_status = request.POST.get('civil_status')
        email = request.POST.get('email')

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        # Normalize and validate contact number: accept only 11 digits (e.g. 09922163095)
        contact_number_raw = contact_number or ''
        contact_digits = ''.join(ch for ch in contact_number_raw if ch.isdigit())
        if len(contact_digits) != 11 or not contact_digits.startswith('09'):
            return render(request, 'register.html', {'error': 'Contact number must be 11 digits and start with 09'})
        contact_number = contact_digits

        try:
            user = User.objects.create_user(username=username, password=password, email=email, role='resident')
            Resident.objects.create(
                user=user,
                first_name=first_name,
                last_name=last_name,
                middle_name=middle_name,
                birth_date=birth_date,
                gender=gender,
                contact_number=contact_number,
                purok=purok,
                address=address,
                civil_status=civil_status
            )
            login(request, user)
            return redirect('core:dashboard')
        except Exception as e:
            return render(request, 'register.html', {'error': 'Registration failed. Please try again.'})

    return render(request, 'register.html')

def logout_user(request):
    if request.method == 'POST':
        logout(request)
        return redirect('authentication:login_user')

@login_required
def register_staff(request):
    if not (request.user.role == 'admin' or request.user.is_superuser):
        messages.error(request, 'Only admins can create staff accounts.')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        role = request.POST.get('role', 'staff')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('authentication:register_staff')

        try:
            user = User.objects.create_user(username=username, password=password, email=email, role=role)
            messages.success(request, f'{role.title()} account created successfully.')
            return redirect('core:dashboard')
        except Exception as e:
            messages.error(request, 'Staff registration failed. Please try again.')
            return redirect('authentication:register_staff')

    return render(request, 'register_staff.html')