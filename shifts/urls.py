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
    path('ajax/open-shift/', views.ajax_open_shift, name='ajax_open_shift'),
    path('ajax/close-shift/', views.ajax_close_shift, name='ajax_close_shift'),
    path('ajax/get-shift-time/<int:shift_id>/', views.ajax_get_shift_time, name='ajax_get_shift_time'),
    path('end-of-shift-report/', views.end_of_shift_report, name='end_of_shift_report'),
    path('report-history/', views.report_history, name='report_history'),
    path('get-report-data/<int:report_id>/', views.get_report_data, name='get_report_data'),
]