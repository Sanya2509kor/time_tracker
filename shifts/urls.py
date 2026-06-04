from django.urls import path
from . import views

urlpatterns = [
    path('', views.shift_list, name='shift_list'),
    path('calendar/', views.shift_calendar, name='shift_calendar'),
    path('report/', views.shift_report, name='shift_report'),
    path('report/daily/', views.daily_report, name='daily_report'),
    path('report/financial/', views.financial_report, name='financial_report'),
    path('create/', views.shift_create, name='shift_create'),
    path('<int:pk>/edit/', views.shift_edit, name='shift_edit'),
    path('get-shift-time/<int:shift_id>/', views.get_shift_time, name='get_shift_time'),
    path('end-of-shift-report/', views.end_of_shift_report, name='end_of_shift_report'),
    path('report-history/', views.report_history, name='report_history'),
]