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
@manager_or_admin_required
def deduction_list(request, employee_id=None):
    """Список списаний"""
    deductions = Deduction.objects.all().select_related('employee')
    if employee_id:
        deductions = deductions.filter(employee_id=employee_id)
    
    # Фильтрация
    employee_id = request.GET.get('employee')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    year = request.GET.get('year')
    month = request.GET.get('month')
    
    if employee_id:
        deductions = deductions.filter(employee_id=employee_id)
    if date_from:
        deductions = deductions.filter(created_date__gte=date_from)
    if date_to:
        deductions = deductions.filter(created_date__lte=date_to)
    if year:
        deductions = deductions.filter(year=year)
    else: 
        year = datetime.now().year
    if month:
        deductions = deductions.filter(month=month)
    else: 
        month = datetime.now().month
    
    # Сортируем
    deductions = deductions.order_by('-created_date', '-id')
    
    # Пагинация
    from django.core.paginator import Paginator
    paginator = Paginator(deductions, 20)  # 20 записей на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Получаем список доступных лет для фильтра
    years = Deduction.objects.dates('created_date', 'year').distinct()
    years = [y.year for y in years]
    
    months = [
        (1, 'Январь'), (2, 'Февраль'), (3, 'Март'), (4, 'Апрель'),
        (5, 'Май'), (6, 'Июнь'), (7, 'Июль'), (8, 'Август'),
        (9, 'Сентябрь'), (10, 'Октябрь'), (11, 'Ноябрь'), (12, 'Декабрь')
    ]
    
    context = {
        'page_obj': page_obj,
        'deductions': deductions,
        'date_from': date_from,
        'date_to': date_to,
        'selected_year': int(year) if year else None,
        'selected_month': int(month) if month else None,
        'years': years,
        'months': months,
    }
    return render(request, 'payroll/deduction_list.html', context)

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
