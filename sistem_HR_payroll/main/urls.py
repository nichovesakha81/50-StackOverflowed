from django.urls import include, path
from . import views

urlpatterns = [
    path('', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('manage-account/', views.manage_account, name='manage_account'),
    path('profil/', views.profile_user, name='profil'),
    path('edit-user/', views.edit_user, name='edit_user'),
    path('delete-user/', views.delete_user, name='delete_user'),
    path('performance/', include('performance.urls')),
    path('payroll/generate/', views.generate_payroll, name='generate_payroll'),
    path('payroll/approval/', views.list_draft_payroll, name='list_draft_payroll'),
    path('payroll/approve/<uuid:payroll_id>/', views.approve_payroll, name='approve_payroll'),
    path('payroll/payslip/<uuid:payroll_id>/', views.view_payslip, name='view_payslip'),
    path('payroll/my-payrolls/', views.my_payrolls, name='my_payrolls'),
    path('payroll/update/<uuid:payroll_id>/', views.update_payroll, name='update_payroll'),
]