from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from AccountApp.models import Patient

from .forms import PrendreRdvForm, UpdateRdvForm
from .models import Appointment

# Maps the status in the URL to the status stored in the database
STATUS_FROM_URL = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


def rdv_par_statut(request, status):
    statut = STATUS_FROM_URL[status]
    rdv_list = Appointment.objects.filter(status=statut)
    context = {'rdv_list': rdv_list, 'statut': statut.label}
    return render(request, 'AppointmentApp/list_rdv.html', context)


def detail_rdv(request, patient_id, rdv_id):
    try:
        rdv = Appointment.objects.get(pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Rendez-vous introuvable")
    return render(request, 'AppointmentApp/detail_rdv.html', {'rdv': rdv})


def mes_rdv(request, patient_id):
    try:
        patient = Patient.objects.get(pk=patient_id)
    except Patient.DoesNotExist:
        raise Http404("Ce patient n'existe pas")
    rdv_list = Appointment.objects.filter(patient=patient).order_by('appointment_date')
    context = {'patient': patient, 'rdv_list': rdv_list}
    return render(request, 'AppointmentApp/mes_rdv.html', context)


class UpdateRdv(UpdateView):
    # No success_url: Django redirects to the model's get_absolute_url()
    form_class = UpdateRdvForm
    template_name = 'AppointmentApp/update_rdv.html'

    # Only pending appointments can be modified (404 otherwise)
    def get_queryset(self):
        return Appointment.objects.filter(status=Appointment.Status.PENDING)


def annuler_rdv(request, patient_id, rdv_id):
    try:
        rdv = Appointment.objects.get(pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Rendez-vous introuvable")
    # Only cancel on POST, never from a simple link (GET)
    if request.method == 'POST':
        rdv.status = Appointment.Status.CANCELLED
        rdv.save()
    return redirect('mes_rdv', patient_id=patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'AppointmentApp/delete_rdv.html'
    context_object_name = 'rdv'

    def get_success_url(self):
        return reverse('mes_rdv', args=[self.object.patient_id])


class ListRdv(ListView):
    model = Appointment
    template_name = 'AppointmentApp/list_rdv.html'
    context_object_name = 'rdv_list'


class DetailRdv(DetailView):
    model = Appointment
    template_name = 'AppointmentApp/detail_rdv.html'
    context_object_name = 'rdv'


class PrendreRdv(CreateView):
    model = Appointment
    form_class = PrendreRdvForm
    template_name = 'AppointmentApp/prendre_rdv.html'

    def form_valid(self, form):
        # The patient comes from the URL, not from the form
        form.instance.patient = get_object_or_404(Patient, pk=self.kwargs['patient_id'])
        return super().form_valid(form)
