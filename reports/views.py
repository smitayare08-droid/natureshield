from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import AnimalReport

def home(request):
    return render(request, 'home.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful. Welcome!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def report_animal(request):
    if request.method == 'POST':
        animal_name = request.POST.get('animal_name')
        species_type = request.POST.get('species_type')
        location = request.POST.get('location')
        description = request.POST.get('description')
        date_seen = request.POST.get('date_seen')
        
        report = AnimalReport.objects.create(
            animal_name=animal_name,
            species_type=species_type,
            location=location,
            description=description,
            date_seen=date_seen,
            reporter=request.user
        )
        messages.success(request, 'Animal sighted report submitted successfully!')
        return redirect('animal_list')

    return render(request, 'reports/report_form.html')

def animal_list(request):
    reports = AnimalReport.objects.all().order_by('-date_seen')
    return render(request, 'reports/animal_list.html', {'reports': reports})
