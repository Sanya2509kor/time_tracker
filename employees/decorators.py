from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.contrib import messages

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.employee.is_admin:
            messages.error(request, 'Доступ запрещен. Требуются права администратора.')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper

def manager_or_admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not (request.user.employee.is_admin or request.user.employee.is_manager):
            messages.error(request, 'Доступ запрещен. Требуются права менеджера или администратора.')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper

def manager_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.employee.is_manager:
            messages.error(request, 'Доступ запрещен. Требуются права менеджера.')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper