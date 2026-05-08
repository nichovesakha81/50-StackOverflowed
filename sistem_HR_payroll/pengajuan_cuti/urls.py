from django.urls import path
from . import views

urlpatterns = [
	path('', views.leave_request_page, name='pengajuan_cuti'),
	path('review/<int:leave_id>/<str:action>/', views.update_leave_status, name='review_leave'),
	path('delete/<int:leave_id>/', views.delete_leave_request, name='delete_leave'),
]
