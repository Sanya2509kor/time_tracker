from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from datetime import datetime
from employees.models import Employee
from employees.decorators import admin_required, manager_or_admin_required
from shifts.models import Shift
from .models import Deduction, SalaryPayment
from .forms import DeductionForm

@login_required
@manager_or_admin_required  # Теперь и менеджеры могут смотреть
def deduction_list(request, employee_id=None):
    """Список списаний"""
    if employee_id:
        deductions = Deduction.objects.filter(employee_id=employee_id)
        employee = get_object_or_404(Employee, id=employee_id)
    else:
        # Менеджеры видят списания всех сотрудников
        if request.user.employee.is_manager and not request.user.employee.is_admin:
            # Менеджер видит списания только своих подчиненных? Если да - добавьте фильтр
            deductions = Deduction.objects.all()
        else:
            deductions = Deduction.objects.all()
        employee = None
    
    return render(request, 'payroll/deduction_list.html', {
        'deductions': deductions,
        'employee': employee
    })

@login_required
@manager_or_admin_required  # Теперь и менеджеры могут добавлять
def deduction_create(request, employee_id=None):
    """Создание списания"""
    if request.method == 'POST':
        form = DeductionForm(request.POST)
        if form.is_valid():
            deduction = form.save()
            messages.success(request, f'Списание добавлено для {deduction.employee.get_full_name()}')
            
            if employee_id:
                return redirect('deduction_list_employee', employee_id=employee_id)
            return redirect('deduction_list')
    else:
        initial = {}
        if employee_id:
            initial['employee'] = get_object_or_404(Employee, id=employee_id)
        form = DeductionForm(initial=initial)
    
    return render(request, 'payroll/deduction_form.html', {'form': form, 'title': 'Добавить списание'})

@login_required
@admin_required  # Удаление только для администраторов (можно изменить на manager_or_admin_required)
def deduction_delete(request, pk):
    """Удаление списания"""
    deduction = get_object_or_404(Deduction, pk=pk)
    employee_id = deduction.employee.id
    
    if request.method == 'POST':
        deduction.delete()
        messages.success(request, 'Списание удалено')
        return redirect('deduction_list_employee', employee_id=employee_id)
    
    return render(request, 'payroll/deduction_confirm_delete.html', {'deduction': deduction})

@login_required
@admin_required
def salary_history(request, employee_id):
    """История зарплат сотрудника"""
    employee = get_object_or_404(Employee, id=employee_id)
    payments = SalaryPayment.objects.filter(employee=employee).order_by('-year', '-month')
    
    return render(request, 'payroll/salary_history.html', {
        'employee': employee,
        'payments': payments
    })

@login_required
@admin_required
def pay_salary(request, employee_id, year, month):
    """Выплата зарплаты за месяц"""
    employee = get_object_or_404(Employee, id=employee_id)
    
    # Проверяем, не было ли уже выплаты
    existing_payment = SalaryPayment.objects.filter(
        employee=employee,
        year=year,
        month=month
    ).first()
    
    if existing_payment:
        messages.warning(request, f'Зарплата за {month}.{year} уже была выплачена')
        return redirect('employee_detail', pk=employee_id)
    
    # Рассчитываем зарплату
    shifts = Shift.objects.filter(
        employee=employee,
        date__year=year,
        date__month=month,
        is_closed=True
    )
    total_earned = sum([s.earnings for s in shifts])
    
    # Исправлено: created_date вместо date
    deductions = Deduction.objects.filter(
        employee=employee,
        year=year,
        month=month
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    net_paid = total_earned - deductions
    
    if request.method == 'POST':
        # Создаем запись о выплате
        SalaryPayment.objects.create(
            employee=employee,
            month=month,
            year=year,
            total_earned=total_earned,
            total_deductions=deductions,
            net_paid=net_paid
        )
        
        messages.success(request, f'Зарплата {employee.get_full_name()} за {month}.{year} выплачена: {net_paid} руб.')
        return redirect('employee_detail', pk=employee_id)
    
    return render(request, 'payroll/payment_confirm.html', {
        'employee': employee,
        'year': year,
        'month': month,
        'total_earned': round(total_earned, 2),
        'total_deductions': round(deductions, 2),
        'net_paid': round(net_paid, 2)
    })
    
# Добавьте эти функции в payroll/views.py, если их нет

@login_required
@admin_required
def deduction_delete(request, pk):
    """Удаление списания"""
    deduction = get_object_or_404(Deduction, pk=pk)
    employee_id = deduction.employee.id
    
    if request.method == 'POST':
        deduction.delete()
        messages.success(request, 'Списание удалено')
        return redirect('deduction_list_employee', employee_id=employee_id)
    
    return render(request, 'payroll/deduction_confirm_delete.html', {'deduction': deduction})