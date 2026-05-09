"""
URL configuration khusus untuk test absensi.
"""

from django.http import HttpResponse
from django.urls import include, path


def stub_view(request, *args, **kwargs):
    """View kosong untuk mengganti URL yang belum diimplementasi di test."""
    return HttpResponse('stub')


urlpatterns = [
    # URL absensi yang sebenarnya diuji
    path('absensi/', include('absensi.urls', namespace='absensi')),

    # Stub untuk URL yang direferensikan navbar.html
    path('profil/', stub_view, name='profil'),
    path('cuti/', stub_view, name='pengajuan_cuti'),
    path('payroll/generate/', stub_view, name='generate_payroll'),
    path('payroll/draft/', stub_view, name='list_draft_payroll'),
    path('payroll/my/', stub_view, name='my_payrolls'),
    path('manage/', stub_view, name='manage_account'),
    path('logout/', stub_view, name='logout'),
    path('accounts/login/', stub_view, name='login'),
    path('performance/', stub_view, name='performance_list'),
]