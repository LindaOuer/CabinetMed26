from django.urls import path

from . import views

urlpatterns = [
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('', views.list_medecin, name='list_medecin'),
    path('medecin/<int:doctor_id>/', views.detail_medecin, name='detail_medecin'),
    path('medecins/cbv/', views.ListMedecinView.as_view(), name='list_medecin_cbv'),
    path('patients/', views.ListPatient.as_view(), name='list_patient'),
]
