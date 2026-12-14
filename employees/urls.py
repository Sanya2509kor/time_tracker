from django.urls import path
from . import views

urlpatterns = [
    path('', views.employee_list, name='employee_list'),
    path('dashboard/', views.my_dashboard, name='my_dashboard'),
    path('my-shifts/', views.my_shifts, name='my_shifts'),
    path('my-deductions/', views.my_deductions, name='my_deductions'),
    path('my-rate-history/', views.my_rate_history, name='my_rate_history'),
    path('<int:pk>/', views.employee_detail, name='employee_detail'),
    path('create/', views.employee_create, name='employee_create'),
    path('<int:pk>/edit/', views.employee_edit, name='employee_edit'),
    path('<int:pk>/delete/', views.employee_delete, name='employee_delete'),
]