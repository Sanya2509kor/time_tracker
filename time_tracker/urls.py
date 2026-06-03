from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from employees.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'), 
    path('employees/', include('employees.urls')),
    path('shifts/', include('shifts.urls')),
    path('payroll/', include('payroll.urls')),
]