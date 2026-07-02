from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('gitar/', views.daftar_gitar, name='daftar_gitar'),
    path('gitar/tambah/', views.tambah_gitar, name='tambah_gitar'),
    path('penjualan/catat/', views.catat_penjualan, name='catat_penjualan'),
]