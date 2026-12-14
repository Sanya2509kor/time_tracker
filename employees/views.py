from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.db.models import Sum, Q
from datetime import datetime, date, timedelta
from decimal import Decimal
from .models import Employee, HourlyRateHistory
from .forms import EmployeeForm, UserCreateForm
from .decorators import admin_required
from shifts.models import Shift
from payroll.models import Deduction, SalaryPayment

@login_required
def dashboard(request):
    """Главная панель в зависимости от роли"""
    employee = request.user.employee
    
    if employee.is_admin:
        return redirect('employee_list')
    elif employee.is_manager:
        return redirect('shift_calendar')
    else:
        return redirect('my_dashboard')

@login_required
def my_dashboard(request):
    """Личный кабинет работника"""
    emp = request.user.employee
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Смены за текущий месяц
    current_month_shifts = Shift.objects.filter(
        employee=emp,
        date__month=current_month,
        date__year=current_year
    ).order_by('-date')  # Сортируем по дате от новых к старым
    
    # Текущий месяц
    shifts = Shift.objects.filter(
        employee=emp,
        date__month=current_month,
        date__year=current_year,
        is_closed=True
    )
    total_hours = sum([float(s.hours_worked) for s in shifts])
    total_earned = sum([float(s.earnings) for s in shifts])
    
    deductions = Deduction.objects.filter(
        employee=emp,
        month=current_month,
        year=current_year
    )
    total_deductions_result = deductions.aggregate(Sum('amount'))['amount__sum']
    total_deductions = float(total_deductions_result) if total_deductions_result else 0.0
    
    net = total_earned - total_deductions
    
    # История по месяцам
    history = []
    months_data = {}
    
    # Собираем данные по месяцам из смен
    all_shifts = Shift.objects.filter(employee=emp, is_closed=True)
    for shift in all_shifts:
        key = f"{shift.date.year}_{shift.date.month}"
        if key not in months_data:
            months_data[key] = {
                'earned': 0.0, 
                'deductions': 0.0, 
                'paid': False,
                'hours': 0.0,
                'shifts_count': 0
            }
        months_data[key]['earned'] += float(shift.earnings)
        months_data[key]['hours'] += float(shift.hours_worked)
        months_data[key]['shifts_count'] += 1
    
    # Собираем данные по списаниям
    all_deductions = Deduction.objects.filter(employee=emp)
    for ded in all_deductions:
        key = f"{ded.year}_{ded.month}"
        if key not in months_data:
            months_data[key] = {
                'earned': 0.0, 
                'deductions': 0.0, 
                'paid': False,
                'hours': 0.0,
                'shifts_count': 0
            }
        months_data[key]['deductions'] += float(ded.amount)
    
    # Проверяем выплаты
    payments = SalaryPayment.objects.filter(employee=emp)
    for payment in payments:
        key = f"{payment.year}_{payment.month}"
        if key in months_data:
            months_data[key]['paid'] = True
    
    # Формируем историю
    for key, data in sorted(months_data.items(), reverse=True):
        year, month = map(int, key.split('_'))
        history.append({
            'year': year,
            'month': month,
            'month_name': get_month_name(month),
            'earned': round(data['earned'], 2),
            'deductions': round(data['deductions'], 2),
            'net': round(data['earned'] - data['deductions'], 2),
            'hours': round(data['hours'], 2),
            'shifts_count': data['shifts_count'],
            'paid': data['paid']
        })
    
    # Последние 5 смен
    recent_shifts = Shift.objects.filter(
        employee=emp,
        is_closed=True
    ).order_by('-date')[:5]
    
    # Последние 5 списаний
    recent_deductions = Deduction.objects.filter(
        employee=emp
    ).order_by('-created_date')[:5]
    
    # История ставок
    rate_history = HourlyRateHistory.objects.filter(employee=emp).order_by('-date')
    
    context = {
        'employee': emp,
        'total_hours': round(total_hours, 2),
        'total_earned': round(total_earned, 2),
        'total_deductions': round(total_deductions, 2),
        'net': round(net, 2),
        'history': history,
        'current_month_shifts': current_month_shifts,
        'recent_shifts': recent_shifts,
        'recent_deductions': recent_deductions,
        'rate_history': rate_history,
        'current_month': get_month_name(current_month),
        'current_year': current_year,
    }
    return render(request, 'employees/dashboard.html', context)

@login_required
def my_shifts(request):
    """Смены сотрудника с фильтрацией"""
    emp = request.user.employee
    
    # Параметры фильтрации
    year = request.GET.get('year')
    month = request.GET.get('month')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    # Базовый запрос - показываем и открытые, и закрытые смены
    shifts = Shift.objects.filter(employee=emp)
    
    # Применяем фильтры
    if year:
        shifts = shifts.filter(date__year=year)
    if month:
        shifts = shifts.filter(date__month=month)
    if date_from:
        shifts = shifts.filter(date__gte=date_from)
    if date_to:
        shifts = shifts.filter(date__lte=date_to)
    
    # Сортируем по дате (новые сверху)
    shifts = shifts.order_by('-date')
    
    # Статистика по отфильтрованным сменам (только закрытые для статистики)
    closed_shifts = shifts.filter(is_closed=True)
    total_hours = sum([float(s.hours_worked) for s in closed_shifts])
    total_earned = sum([float(s.earnings) for s in closed_shifts])
    
    # Пагинация
    from django.core.paginator import Paginator
    paginator = Paginator(shifts, 32)  # 32 смен на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Устанавливаем значения по умолчанию для выбранного года и месяца
    current_year = datetime.now().year
    current_month = datetime.now().month
    
    selected_year = int(year) if year else current_year
    selected_month = int(month) if month else current_month
    
    context = {
        'page_obj': page_obj,
        'shifts': page_obj.object_list,
        'total_hours': round(total_hours, 2),
        'total_earned': round(total_earned, 2),
        'selected_year': selected_year,
        'selected_month': selected_month,
        'date_from': date_from,
        'date_to': date_to,
        'years': range(2020, datetime.now().year + 1),
        'current_year': current_year,
        'current_month': current_month,
        'months': [
            (1, 'Январь'), (2, 'Февраль'), (3, 'Март'), (4, 'Апрель'),
            (5, 'Май'), (6, 'Июнь'), (7, 'Июль'), (8, 'Август'),
            (9, 'Сентябрь'), (10, 'Октябрь'), (11, 'Ноябрь'), (12, 'Декабрь')
        ],
    }
    return render(request, 'employees/my_shifts.html', context)


@login_required
def my_deductions(request):
    """Списания сотрудника"""
    emp = request.user.employee
    
    # Параметры фильтрации
    year = request.GET.get('year', datetime.now().year)
    month = request.GET.get('month')
    
    deductions = Deduction.objects.filter(employee=emp)
    
    if year:
        deductions = deductions.filter(year=year)
    if month:
        deductions = deductions.filter(month=month)
    else: 
        current_month = datetime.now().month
        deductions = deductions.filter(month=current_month)
        month = current_month
    
    deductions = deductions.order_by('-created_date')
    
    total_deductions_result = deductions.aggregate(Sum('amount'))
    total_deductions = float(total_deductions_result['amount__sum']) if total_deductions_result['amount__sum'] else 0.0
    
    context = {
        'deductions': deductions,
        'total_deductions': round(total_deductions, 2),
        'selected_year': int(year),
        'selected_month': int(month) if month else None,
        'years': range(2020, datetime.now().year + 1),
        'months': [
            (1, 'Январь'), (2, 'Февраль'), (3, 'Март'), (4, 'Апрель'),
            (5, 'Май'), (6, 'Июнь'), (7, 'Июль'), (8, 'Август'),
            (9, 'Сентябрь'), (10, 'Октябрь'), (11, 'Ноябрь'), (12, 'Декабрь')
        ],
    }
    return render(request, 'employees/my_deductions.html', context)

@login_required
def my_rate_history(request):
    """История изменения ставок сотрудника"""
    emp = request.user.employee
    rate_history = HourlyRateHistory.objects.filter(employee=emp).order_by('-date')
    
    # Текущая ставка
    current_rate = emp.hourly_rate
    
    context = {
        'rate_history': rate_history,
        'current_rate': current_rate,
    }
    return render(request, 'employees/my_rate_history.html', context)

def get_month_name(month):
    months = {
        1: 'Январь', 2: 'Февраль', 3: 'Март', 4: 'Апрель',
        5: 'Май', 6: 'Июнь', 7: 'Июль', 8: 'Август',
        9: 'Сентябрь', 10: 'Октябрь', 11: 'Ноябрь', 12: 'Декабрь'
    }
    return months.get(month, '')



@login_required
@admin_required
def employee_list(request):
    """Список сотрудников (только администратор)"""
    employees = Employee.objects.all()
    return render(request, 'employees/employee_list.html', {'employees': employees})

@login_required
@admin_required
def employee_detail(request, pk):
    """Детальная страница сотрудника"""
    employee = get_object_or_404(Employee, pk=pk)
    
    # Получаем параметры фильтрации
    year = request.GET.get('year', datetime.now().year)
    month = request.GET.get('month', datetime.now().month)
    
    try:
        year = int(year)
        month = int(month)
    except:
        year = datetime.now().year
        month = datetime.now().month
    
    # Смены за выбранный месяц
    shifts = Shift.objects.filter(
        employee=employee,
        date__year=year,
        date__month=month
    ).order_by('-date')
    
    total_hours = sum([s.hours_worked for s in shifts if s.is_closed])
    total_earned = sum([s.earnings for s in shifts if s.is_closed])
    
    # Списания
    deductions = Deduction.objects.filter(
        employee=employee,
        year=year,
        month=month
    )
    total_deductions = deductions.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Выплата за этот месяц
    payment = SalaryPayment.objects.filter(
        employee=employee,
        year=year,
        month=month
    ).first()
    
    context = {
        'employee': employee,
        'shifts': shifts,
        'deductions': deductions,
        'total_hours': round(total_hours, 2),
        'total_earned': round(total_earned, 2),
        'total_deductions': round(total_deductions, 2),
        'net': round(total_earned - total_deductions, 2),
        'payment': payment,
        'selected_year': year,
        'selected_month': month,
        'months': get_months_list(),
        'years': range(2020, datetime.now().year + 1),
    }
    return render(request, 'employees/employee_detail.html', context)

@login_required
@admin_required
def employee_create(request):
    """Создание сотрудника"""
    if request.method == 'POST':
        user_form = UserCreateForm(request.POST)
        employee_form = EmployeeForm(request.POST)
        
        if user_form.is_valid() and employee_form.is_valid():
            # Создаем пользователя
            username = user_form.cleaned_data['username']
            password = user_form.cleaned_data['password']
            email = user_form.cleaned_data.get('email', '')
            
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=employee_form.cleaned_data['first_name'],
                last_name=employee_form.cleaned_data['last_name']
            )
            
            # Создаем сотрудника, связывая с пользователем
            employee = employee_form.save(commit=False)
            employee.user = user
            employee.save()
            
            messages.success(request, f'Сотрудник {employee.get_full_name()} создан. Логин: {username}, Пароль: {password}')
            
            return redirect('employee_detail', pk=employee.pk)
    else:
        user_form = UserCreateForm()
        employee_form = EmployeeForm()
    
    return render(request, 'employees/employee_form.html', {
        'user_form': user_form,
        'employee_form': employee_form,
        'title': 'Создание сотрудника'
    })

@login_required
@admin_required
def employee_edit(request, pk):
    """Редактирование сотрудника"""
    employee = get_object_or_404(Employee, pk=pk)
    old_rate = employee.hourly_rate
    
    if request.method == 'POST':
        employee_form = EmployeeForm(request.POST, instance=employee)
        
        if employee_form.is_valid():
            employee = employee_form.save()
            
            # Проверяем, изменилась ли ставка
            if old_rate != employee.hourly_rate:
                # Сохраняем историю изменения ставки
                HourlyRateHistory.objects.create(
                    employee=employee,
                    hourly_rate=employee.hourly_rate,
                    date=datetime.now().date(),
                    changed_by=request.user
                )
                messages.warning(request, f'Ставка изменена! Была: {old_rate} ₽/час, Стала: {employee.hourly_rate} ₽/час')
            
            # Обновляем данные пользователя
            user = employee.user
            user.first_name = employee.first_name
            user.last_name = employee.last_name
            user.email = employee.email or ''
            user.save()
            
            messages.success(request, f'Данные сотрудника {employee.get_full_name()} обновлены')
            return redirect('employee_detail', pk=employee.pk)
    else:
        employee_form = EmployeeForm(instance=employee)
    
    # Получаем историю изменения ставок
    rate_history = HourlyRateHistory.objects.filter(employee=employee).order_by('-date')
    
    return render(request, 'employees/employee_form.html', {
        'employee_form': employee_form,
        'employee': employee,
        'title': 'Редактирование сотрудника',
        'is_edit': True,
        'rate_history': rate_history,  # Добавляем историю в контекст
    })

@login_required
@admin_required
def employee_delete(request, pk):
    """Удаление сотрудника"""
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        user = employee.user
        full_name = employee.get_full_name()
        user.delete()  # Каскадно удалит и сотрудника
        messages.success(request, f'Сотрудник {full_name} удален')
        return redirect('employee_list')
    
    return render(request, 'employees/employee_confirm_delete.html', {'employee': employee})

def get_month_name(month):
    months = {
        1: 'Январь', 2: 'Февраль', 3: 'Март', 4: 'Апрель',
        5: 'Май', 6: 'Июнь', 7: 'Июль', 8: 'Август',
        9: 'Сентябрь', 10: 'Октябрь', 11: 'Ноябрь', 12: 'Декабрь'
    }
    return months.get(month, '')

def get_months_list():
    return [(i, get_month_name(i)) for i in range(1, 13)]