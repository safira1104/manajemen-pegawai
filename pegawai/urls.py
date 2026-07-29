from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_pegawai, name='dashboard'),
    path('tambah/', views.tambah_pegawai, name='tambah'),
    path('edit/<int:id>/', views.edit_pegawai, name='edit'),
    path('hapus/<int:id>/', views.hapus_pegawai, name='hapus'),
]