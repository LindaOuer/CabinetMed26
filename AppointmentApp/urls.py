from django.urls import path, re_path

from . import views

urlpatterns = [
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$",
            views.rdv_par_statut, name='rdv_par_statut'),
    path('<int:patient_id>/<int:rdv_id>/', views.detail_rdv, name='detail_rdv'),
    path('<int:patient_id>/', views.mes_rdv, name='mes_rdv'),
    path('<int:pk>/modifier/', views.UpdateRdv.as_view(), name='update_rdv'),
    path('<int:patient_id>/<int:rdv_id>/annuler/', views.annuler_rdv, name='annuler_rdv'),
    path('<int:pk>/supprimer/', views.DeleteRdv.as_view(), name='delete_rdv'),
    path('', views.ListRdv.as_view(), name='list_rdv'),
    path('detail/<int:pk>/', views.DetailRdv.as_view(), name='detail_rdv_cbv'),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
]
