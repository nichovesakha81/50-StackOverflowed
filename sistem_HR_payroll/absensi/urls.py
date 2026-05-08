from django.urls import path
from . import views

app_name = 'absensi'

urlpatterns = [
    # Karyawan
    path('clock-in/', views.clock_in, name='clock_in'),
    path('clock-out/', views.clock_out, name='clock_out'),
    path('riwayat/', views.my_attendance, name='my_attendance'),

    # Manager / HR
    path('semua/', views.attendance_list, name='attendance_list'),
    path('detail/<int:pk>/', views.attendance_detail, name='attendance_detail'),
]