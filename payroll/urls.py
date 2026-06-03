from django.urls import path
from . import views

urlpatterns = [
    path('deductions/', views.deduction_list, name='deduction_list'),
    path('deductions/employee/<int:employee_id>/', views.deduction_list, name='deduction_list_employee'),
    path('deductions/create/', views.deduction_create, name='deduction_create'),
    path('deductions/create/<int:employee_id>/', views.deduction_create, name='deduction_create'),
    path('deductions/<int:pk>/delete/', views.deduction_delete, name='deduction_delete'),
    path('salary/<int:employee_id>/', views.salary_history, name='salary_history'),
    path('pay/<int:employee_id>/<int:year>/<int:month>/', views.pay_salary, name='pay_salary'),
]