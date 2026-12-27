from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.views.generic import ListView

from .models import Doctor, Patient


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


def list_medecin(request):
    doctors_list = Doctor.objects.all().order_by('username')
    context = {'doctors_list': doctors_list}
    return render(request, 'AccountApp/list_medecin.html', context)


def detail_medecin(request, doctor_id):
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:
        raise Http404("Ce médecin n'existe pas")
    context = {
        'doctor': doctor,
        'appointments': doctor.appointments.all(),
        'patients': Patient.objects.filter(appointments__doctor=doctor).distinct(),
    }
    return render(request, 'AccountApp/detail_medecin.html', context)


class ListMedecinView(ListView):
    model = Doctor
    ordering = ['username']
    template_name = 'AccountApp/list_medecin.html'
    context_object_name = 'doctors_list'


class ListPatient(ListView):
    model = Patient
    ordering = ['last_name']
    template_name = 'AccountApp/list_patient.html'
    context_object_name = 'patients_list'
