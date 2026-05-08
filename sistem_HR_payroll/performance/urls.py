from django.urls import path
from . import views

urlpatterns = [
    path('', views.performance_list, name='performance_list'),
    path('create/', views.performance_create, name='performance_create'),
    path('<uuid:eval_id>/', views.performance_detail, name='performance_detail'),
    path('<uuid:eval_id>/edit/', views.performance_edit, name='performance_edit'),
    path('<uuid:eval_id>/delete/', views.performance_delete, name='performance_delete'),
]