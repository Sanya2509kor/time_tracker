from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime, date, timedelta, time
from decimal import Decimal
from django.db.models import Sum, Count, Q
from employees.models import Employee
from employees.decorators import manager_or_admin_required, admin_required
from .models import Shift
from .forms import ShiftForm, DateRangeForm
from payroll.models import Deduction, SalaryPayment

@login_required
@manager_or_admin_required
def shift_list(request):
    """Список смен"""
    shifts = Shift.objects.all().select_related('employee')
    
    # Фильтрация
    employee_id = request.GET.get('employee')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if employee_id:
        shifts = shifts.filter(employee_id=employee_id)
    if date_from:
        shifts = shifts.filter(date__gte=date_from)
    if date_to:
        shifts = shifts.filter(date__lte=date_to)
    
    employees = Employee.objects.all()
    
    # Подготавливаем данные для отображения
    shifts_data = []
    for shift in shifts:
        shifts_data.append({
            'id': shift.id,
            'date': shift.date,
            'employee': shift.employee,
            'start_time': shift.start_time,
            'end_time': shift.end_time,
            'is_closed': shift.is_closed,
            'hours_worked': float(shift.hours_worked) if shift.hours_worked else 0,
            'earnings': float(shift.earnings) if shift.earnings else 0,
        })
    
    context = {
        'shifts': shifts_data,
        'employees': employees,
        'selected_employee': employee_id,
        'date_from': date_from,
        'date_to': date_to,
    }
    return render(request, 'shifts/shift_list.html', context)

@login_required
@manager_or_admin_required
def shift_calendar(request):
    """Календарь смен для менеджера - только текущий день и дни с открытыми сменами"""
    employees = Employee.objects.all()
    
    # Получаем текущее локальное время и дату
    now_local = timezone.localtime(timezone.now())
    today = now_local.date()
    
    # Находим все дни, в которых есть открытые смены
    open_shifts_dates = Shift.objects.filter(
        is_closed=False
    ).values_list('date', flat=True).distinct()
    
    # Формируем список дат для отображения
    dates_set = set(open_shifts_dates)
    dates_set.add(today)  # Всегда добавляем сегодняшний день
    
    # Преобразуем в отсортированный список
    dates = sorted(list(dates_set))
    
    if request.method == 'POST':
        action = request.POST.get('action')
        employee_id = request.POST.get('employee_id')
        shift_date_str = request.POST.get('date')
        
        if shift_date_str:
            shift_date = datetime.strptime(shift_date_str, '%Y-%m-%d').date()
        else:
            shift_date = today
        
        employee = get_object_or_404(Employee, id=employee_id)
        
        if action == 'open':
            # Проверяем, можно ли открыть смену только на сегодня
            if shift_date != today:
                messages.error(request, f'Нельзя открыть смену на {shift_date.strftime("%d.%m.%Y")}.')
                return redirect('shift_calendar')
            
            existing_shift = Shift.objects.filter(
                employee=employee,
                date=shift_date,
                is_closed=False
            ).first()
            
            if existing_shift:
                messages.warning(request, f'У {employee.get_full_name()} уже есть открытая смена')
            else:
                # Получаем время из формы - теперь просто берем значение из поля start_time
                start_time_str = request.POST.get('start_time')
                if start_time_str:
                    try:
                        start_time = datetime.strptime(start_time_str, '%H:%M').time()
                    except (ValueError, TypeError):
                        start_time = timezone.localtime(timezone.now()).time()
                else:
                    start_time = timezone.localtime(timezone.now()).time()
                
                Shift.objects.create(
                    employee=employee,
                    date=shift_date,
                    start_time=start_time
                )
                messages.success(request, f'Смена открыта для {employee.get_full_name()} в {start_time.strftime("%H:%M")}')
                
        elif action == 'close':
            shift = get_object_or_404(Shift, id=request.POST.get('shift_id'))
            
            # Получаем время из формы - просто берем значение из поля end_time
            end_time_str = request.POST.get('end_time')
            if end_time_str:
                try:
                    end_time = datetime.strptime(end_time_str, '%H:%M').time()
                except (ValueError, TypeError):
                    end_time = timezone.localtime(timezone.now()).time()
            else:
                end_time = timezone.localtime(timezone.now()).time()
            
            shift.end_time = end_time
            shift.is_closed = True
            shift.save()
            
            hours = float(shift.hours_worked)
            messages.success(request, f'Смена закрыта для {employee.get_full_name()}. Отработано: {hours} часов')
        
        return redirect('shift_calendar')
    
    # Получаем все открытые смены для отображения
    shifts_data = {}
    for emp in employees:
        for d in dates:
            shift = Shift.objects.filter(employee=emp, date=d, is_closed=False).first()
            if shift:
                shifts_data[f"{emp.id}_{d}"] = shift
    
    # Создаем список дат с информацией
    dates_info = []
    for d in dates:
        dates_info.append({
            'date': d,
            'is_today': d == today,
            'has_open_shifts': d in open_shifts_dates,
        })
    
    context = {
        'employees': employees,
        'dates_info': dates_info,
        'shifts_data': shifts_data,
        'today': today,
    }
    return render(request, 'shifts/shift_calendar.html', context)


@login_required
@manager_or_admin_required
def shift_create(request):
    """Создание смены вручную"""
    if request.method == 'POST':
        form = ShiftForm(request.POST)
        if form.is_valid():
            shift = form.save()
            messages.success(request, f'Смена создана для {shift.employee.get_full_name()}')
            return redirect('shift_list')
    else:
        form = ShiftForm()
    
    return render(request, 'shifts/shift_form.html', {'form': form, 'title': 'Создание смены'})

@login_required
@manager_or_admin_required
def shift_edit(request, pk):
    """Редактирование смены"""
    shift = get_object_or_404(Shift, pk=pk)
    
    if request.method == 'POST':
        form = ShiftForm(request.POST, instance=shift)
        if form.is_valid():
            form.save()
            messages.success(request, 'Смена обновлена')
            return redirect('shift_list')
    else:
        form = ShiftForm(instance=shift)
    
    return render(request, 'shifts/shift_form.html', {'form': form, 'title': 'Редактирование смены', 'shift': shift})

@login_required
@manager_or_admin_required
def shift_report(request):
    """Отчет по сменам с выбором периода"""
    employees = Employee.objects.all()
    current_month = datetime.now().month
    current_year = datetime.now().year
    
    # Обработка формы периода
    form = DateRangeForm(request.GET or None)
    
    # Базовый запрос
    shifts_query = Shift.objects.filter(is_closed=True)
    
    if form.is_valid():
        date_from = form.cleaned_data.get('date_from')
        date_to = form.cleaned_data.get('date_to')
        employee = form.cleaned_data.get('employee')
        
        if date_from:
            shifts_query = shifts_query.filter(date__gte=date_from)
        if date_to:
            shifts_query = shifts_query.filter(date__lte=date_to)
        if employee:
            shifts_query = shifts_query.filter(employee=employee)
            employees = [employee]
        else:
            employees = Employee.objects.all()
    else:
        # По умолчанию текущий месяц
        date_from = date(current_year, current_month, 1)
        date_to = date(current_year, current_month, 30)
        shifts_query = shifts_query.filter(date__gte=date_from, date__lte=date_to)
    
    # Собираем данные для отчета
    report_data = []
    total_hours_all = 0
    total_earned_all = 0
    total_shifts = 0
    
    for emp in employees:
        emp_shifts = shifts_query.filter(employee=emp)
        
        if not emp_shifts.exists():
            continue
        
        total_hours = sum([float(s.hours_worked) for s in emp_shifts])
        total_earned = sum([float(s.earnings) for s in emp_shifts])
        
        # Собираем ставки для этого сотрудника за период
        rates = []
        for shift in emp_shifts:
            if shift.hourly_rate_at_time:
                rates.append(float(shift.hourly_rate_at_time))
            elif shift.employee.hourly_rate:
                rates.append(float(shift.employee.hourly_rate))
        
        average_rate = sum(rates) / len(rates) if rates else 0
        min_rate = min(rates) if rates else 0
        max_rate = max(rates) if rates else 0
        
        report_data.append({
            'employee': emp,
            'total_hours': round(total_hours, 2),
            'total_earned': round(total_earned, 2),
            'shifts_count': emp_shifts.count(),
            'average_rate': round(average_rate, 2),
            'min_rate': round(min_rate, 2),
            'max_rate': round(max_rate, 2),
        })
        
        total_hours_all += total_hours
        total_earned_all += total_earned
        total_shifts += emp_shifts.count()
    
    # Сортируем по фамилии
    report_data.sort(key=lambda x: x['employee'].last_name)
    
    context = {
        'report_data': report_data,
        'form': form,
        'total_hours_all': round(total_hours_all, 2),
        'total_earned_all': round(total_earned_all, 2),
        'total_shifts': total_shifts,
        'date_from': date_from if 'date_from' in locals() else None,
        'date_to': date_to if 'date_to' in locals() else None,
        'months': [
            (1, 'Январь'), (2, 'Февраль'), (3, 'Март'), (4, 'Апрель'),
            (5, 'Май'), (6, 'Июнь'), (7, 'Июль'), (8, 'Август'),
            (9, 'Сентябрь'), (10, 'Октябрь'), (11, 'Ноябрь'), (12, 'Декабрь')
        ],
        'current_year': current_year,
        'years': range(2020, current_year + 1)
    }
    return render(request, 'shifts/shift_report.html', context)

@login_required
@manager_or_admin_required
def daily_report(request):
    """Дневной отчет по сменам"""
    
    # Получаем дату из GET
    report_date_str = request.GET.get('date')
    today = timezone.localtime(timezone.now()).date()
    
    if report_date_str:
        try:
            report_date = datetime.strptime(report_date_str, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            report_date = today
    else:
        report_date = today
    
    # Вычисляем предыдущий и следующий день
    prev_date = report_date - timedelta(days=1)
    next_date = report_date + timedelta(days=1)
    
    # Смены за выбранный день (только закрытые)
    shifts = Shift.objects.filter(
        date=report_date,
        is_closed=True
    ).select_related('employee')
    
    # Группируем по сотрудникам
    employees_summary = {}
    total_hours = 0
    total_earned = 0
    
    for shift in shifts:
        emp_id = shift.employee.id
        hours = float(shift.hours_worked)
        earnings = float(shift.earnings)
        
        if emp_id not in employees_summary:
            employees_summary[emp_id] = {
                'employee': shift.employee,
                'total_hours': 0,
                'total_earnings': 0,
                'shifts': []
            }
        
        employees_summary[emp_id]['total_hours'] += hours
        employees_summary[emp_id]['total_earnings'] += earnings
        employees_summary[emp_id]['shifts'].append(shift)
        
        total_hours += hours
        total_earned += earnings
        
    # Преобразуем в список для шаблона
    daily_data = []
    for emp_data in employees_summary.values():
        daily_data.append({
            'employee': emp_data['employee'],
            'total_hours': round(emp_data['total_hours'], 2),
            'total_earnings': round(emp_data['total_earnings'], 2),
            'shifts_count': len(emp_data['shifts']),
            'shifts': emp_data['shifts']
        })
    
    # Сортируем по фамилии
    daily_data.sort(key=lambda x: x['employee'].last_name)
    
    # Количество уникальных сотрудников
    unique_employees_count = len(employees_summary)

    if unique_employees_count > 0:
        total_earned_middle = total_earned / unique_employees_count
    else:
        total_earned_middle = 0
    
    # Открытые смены
    open_shifts = Shift.objects.filter(
        date=report_date,
        is_closed=False
    ).select_related('employee')
    
    context = {
        'daily_data': daily_data,
        'open_shifts': open_shifts,
        'report_date': report_date,
        'prev_date': prev_date,
        'next_date': next_date,
        'today': today,
        'total_hours': round(total_hours, 2),
        'total_earned': round(total_earned, 2),
        'total_earned_middle': round(total_earned_middle, 2),
        'unique_employees_count': unique_employees_count,
    }
    return render(request, 'shifts/daily_report.html', context)

@login_required
@admin_required
def financial_report(request):
    """Финансовый отчет за период"""
    # Форма для выбора периода
    form = DateRangeForm(request.GET or None)
    
    # Базовые запросы
    shifts_query = Shift.objects.filter(is_closed=True)
    deductions_query = Deduction.objects.all()
    payments_query = SalaryPayment.objects.all()
    
    date_from = None
    date_to = None
    employee = None
    
    if form.is_valid():
        date_from = form.cleaned_data.get('date_from')
        date_to = form.cleaned_data.get('date_to')
        employee = form.cleaned_data.get('employee')
        
        if date_from:
            shifts_query = shifts_query.filter(date__gte=date_from)
            deductions_query = deductions_query.filter(created_date__gte=date_from)
            payments_query = payments_query.filter(payment_date__date__gte=date_from)
        if date_to:
            shifts_query = shifts_query.filter(date__lte=date_to)
            deductions_query = deductions_query.filter(created_date__lte=date_to)
            payments_query = payments_query.filter(payment_date__date__lte=date_to)
        if employee:
            shifts_query = shifts_query.filter(employee=employee)
            deductions_query = deductions_query.filter(employee=employee)
            payments_query = payments_query.filter(employee=employee)
    
    # Расчеты
    total_earned = float(sum([float(s.earnings) for s in shifts_query]))
    
    total_deductions_result = deductions_query.aggregate(total=Sum('amount'))
    total_deductions = float(total_deductions_result['total']) if total_deductions_result['total'] else 0.0
    
    total_paid_result = payments_query.aggregate(total=Sum('net_paid'))
    total_paid = float(total_paid_result['total']) if total_paid_result['total'] else 0.0
    
    # Данные по сотрудникам
    employees_data = []
    if employee:
        employees_list = [employee]
    else:
        employees_list = Employee.objects.all()
    
    for emp in employees_list:
        emp_shifts = shifts_query.filter(employee=emp)
        emp_deductions = deductions_query.filter(employee=emp)
        emp_payments = payments_query.filter(employee=emp)
        
        emp_earned = sum([float(s.earnings) for s in emp_shifts])
        
        emp_deductions_result = emp_deductions.aggregate(total=Sum('amount'))
        emp_deductions_sum = emp_deductions_result['total'] if emp_deductions_result['total'] else 0
        
        emp_paid_result = emp_payments.aggregate(total=Sum('net_paid'))
        emp_paid = emp_paid_result['total'] if emp_paid_result['total'] else 0
        
        if emp_earned > 0 or emp_deductions_sum > 0:
            employees_data.append({
                'employee': emp,
                'earned': round(emp_earned, 2),
                'deductions': round(float(emp_deductions_sum), 2),
                'paid': round(float(emp_paid), 2),
                'balance': round(emp_earned - float(emp_deductions_sum) - float(emp_paid), 2),
                'shifts_count': emp_shifts.count()
            })
    
    context = {
        'form': form,
        'date_from': date_from,
        'date_to': date_to,
        'total_earned': round(total_earned, 2),
        'total_deductions': round(float(total_deductions), 2),
        'total_paid': round(float(total_paid), 2),
        'balance': round(total_earned - float(total_deductions) - float(total_paid), 2),
        'employees_data': employees_data,
        'employee': employee,
    }
    return render(request, 'shifts/financial_report.html', context)



from django.http import JsonResponse

@login_required
@manager_or_admin_required
def get_shift_time(request, shift_id):
    """Получение времени начала смены для отображения в модальном окне"""
    shift = get_object_or_404(Shift, id=shift_id)
    return JsonResponse({
        'start_time': shift.start_time.strftime('%H:%M') if shift.start_time else 'Не указано'
    })


@login_required
@manager_or_admin_required
def end_of_shift_report(request):
    """Отчет конца смены с распределением выручки"""
    
    today = timezone.localtime(timezone.now()).date()
    
    # Проверяем, есть ли открытые смены
    open_shifts = Shift.objects.filter(is_closed=False)
    has_open_shifts = open_shifts.exists()
    
    # Получаем всех сотрудников с закрытыми сменами за сегодня
    employees_with_shifts = Employee.objects.filter(
        shifts__date=today,
        shifts__is_closed=True
    ).distinct()
    
    if request.method == 'POST':
        selected_employees = request.POST.getlist('selected_employees')
        revenue = request.POST.get('revenue')
        shift_hours = request.POST.get('shift_hours', 12)
        
        if not selected_employees:
            messages.error(request, 'Выберите хотя бы одного сотрудника')
            return redirect('end_of_shift_report')
        
        if not revenue:
            messages.error(request, 'Введите выручку за день')
            return redirect('end_of_shift_report')
        
        try:
            revenue = float(revenue)
            shift_hours = float(shift_hours)
        except ValueError:
            messages.error(request, 'Неверный формат чисел')
            return redirect('end_of_shift_report')
        
        # Получаем выбранных сотрудников
        employees = Employee.objects.filter(id__in=selected_employees)
        
        # Собираем данные по часам работы
        employee_hours = []
        total_hours = 0
        
        for employee in employees:
            # Получаем все смены сотрудника за сегодня
            shifts = Shift.objects.filter(
                employee=employee,
                date=today,
                is_closed=True
            )
            
            hours = sum([float(s.hours_worked) for s in shifts])
            employee_hours.append({
                'employee': employee,
                'hours': hours
            })
            total_hours += hours
        
        if total_hours == 0:
            messages.error(request, 'У выбранных сотрудников нет отработанных часов за сегодня')
            return redirect('end_of_shift_report')
        
        # НОВАЯ ФОРМУЛА:
        # Сначала находим сколько "смен" отработано: total_hours / shift_hours
        # Затем делим выручку на это количество: revenue / (total_hours / shift_hours)
        # Упрощенно: revenue * shift_hours / total_hours - это выручка за одну "условную смену"
        revenue_per_shift = (revenue * shift_hours) / total_hours if total_hours > 0 else 0
        
        # Рассчитываем выручку на каждого сотрудника
        report_data = []
        for item in employee_hours:
            # Выручка сотрудника = (часы сотрудника / часы смены) * выручка за смену
            # Или упрощенно: (часы сотрудника * revenue_per_shift) / shift_hours
            revenue_per_employee = (item['hours'] * revenue_per_shift) / shift_hours if shift_hours > 0 else 0
            
            report_data.append({
                'employee': item['employee'],
                'hours': round(item['hours'], 2),
                'revenue': round(revenue_per_employee, 2),
                'percentage': round((item['hours'] / total_hours) * 100, 1) if total_hours > 0 else 0
            })
        
        # Сортируем по выручке
        report_data.sort(key=lambda x: x['revenue'], reverse=True)
        
        context = {
            'employees_with_shifts': employees_with_shifts,
            'report_data': report_data,
            'revenue': revenue,
            'shift_hours': shift_hours,
            'total_hours': round(total_hours, 2),
            'revenue_per_shift': round(revenue_per_shift, 2),
            'has_open_shifts': has_open_shifts,
            'show_report': True,
        }
        return render(request, 'shifts/end_of_shift_report.html', context)
    
    context = {
        'employees_with_shifts': employees_with_shifts,
        'has_open_shifts': has_open_shifts,
        'show_report': False,
    }
    return render(request, 'shifts/end_of_shift_report.html', context)


# Добавьте в начало файла imports
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
import base64
from datetime import datetime
from .models import ShiftReport  # Создадим эту модель


@login_required
@manager_or_admin_required
def end_of_shift_report(request):
    """Отчет конца смены с распределением выручки"""
    
    today = timezone.localtime(timezone.now()).date()
    
    # Проверяем, есть ли открытые смены
    open_shifts = Shift.objects.filter(is_closed=False)
    has_open_shifts = open_shifts.exists()
    
    # Получаем историю отчетов
    report_history = ShiftReport.objects.filter(
        created_by=request.user.employee
    )[:10] if 'ShiftReport' in globals() else []
    
    # Получаем всех сотрудников с закрытыми сменами за сегодня
    employees_with_shifts = Employee.objects.filter(
        shifts__date=today,
        shifts__is_closed=True
    ).distinct()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'save_screenshot':
            # Сохранение скриншота
            screenshot_data = request.POST.get('screenshot')
            report_date = request.POST.get('report_date')
            revenue = request.POST.get('revenue')
            shift_hours = request.POST.get('shift_hours')
            report_data_json = request.POST.get('report_data')
            
            if screenshot_data and screenshot_data.startswith('data:image'):
                # Конвертируем base64 в файл
                format, imgstr = screenshot_data.split(';base64,')
                ext = format.split('/')[-1]
                filename = f"reports/shift_report_{report_date}_{datetime.now().strftime('%H%M%S')}.{ext}"
                
                from django.core.files.base import ContentFile
                import base64
                
                # Сохраняем в модель если есть
                if 'ShiftReport' in globals():
                    report = ShiftReport.objects.create(
                        date=report_date,
                        revenue=revenue,
                        shift_hours=shift_hours,
                        data=json.loads(report_data_json) if report_data_json else {},
                        created_by=request.user.employee
                    )
                    # Сохраняем скриншот
                    report.screenshot.save(filename, ContentFile(base64.b64decode(imgstr)))
                    messages.success(request, 'Отчет сохранен в историю!')
                else:
                    messages.warning(request, 'Функция сохранения временно недоступна')
            
            return redirect('end_of_shift_report')
        
        # Обычная обработка отчета
        selected_employees = request.POST.getlist('selected_employees')
        revenue = request.POST.get('revenue')
        shift_hours = request.POST.get('shift_hours', 12)
        
        if not selected_employees:
            messages.error(request, 'Выберите хотя бы одного сотрудника')
            return redirect('end_of_shift_report')
        
        if not revenue:
            messages.error(request, 'Введите выручку за день')
            return redirect('end_of_shift_report')
        
        try:
            revenue = float(revenue)
            shift_hours = float(shift_hours)
        except ValueError:
            messages.error(request, 'Неверный формат чисел')
            return redirect('end_of_shift_report')
        
        # Получаем выбранных сотрудников
        employees = Employee.objects.filter(id__in=selected_employees)
        
        # Собираем данные по часам работы
        employee_hours = []
        total_hours = 0
        
        for employee in employees:
            shifts = Shift.objects.filter(
                employee=employee,
                date=today,
                is_closed=True
            )
            
            hours = sum([float(s.hours_worked) for s in shifts])
            employee_hours.append({
                'employee': employee,
                'hours': hours
            })
            total_hours += hours
        
        if total_hours == 0:
            messages.error(request, 'У выбранных сотрудников нет отработанных часов за сегодня')
            return redirect('end_of_shift_report')
        
        # Рассчитываем выручку
        revenue_per_shift = (revenue * shift_hours) / total_hours if total_hours > 0 else 0
        
        report_data = []
        for item in employee_hours:
            revenue_per_employee = (item['hours'] * revenue_per_shift) / shift_hours if shift_hours > 0 else 0
            
            report_data.append({
                'employee_id': item['employee'].id,
                'employee_name': item['employee'].get_full_name(),
                'hourly_rate': float(item['employee'].hourly_rate),
                'hours': round(item['hours'], 2),
                'revenue': round(revenue_per_employee, 2),
                'percentage': round((item['hours'] / total_hours) * 100, 1) if total_hours > 0 else 0
            })
        
        report_data.sort(key=lambda x: x['revenue'], reverse=True)
        
        # Сохраняем отчет в историю если модель существует
        if 'ShiftReport' in globals():
            ShiftReport.objects.create(
                date=today,
                revenue=revenue,
                shift_hours=shift_hours,
                data={
                    'employees': report_data,
                    'total_hours': total_hours,
                    'revenue_per_shift': revenue_per_shift
                },
                created_by=request.user.employee
            )
            messages.success(request, 'Отчет сохранен в историю!')
        
        context = {
            'employees_with_shifts': employees_with_shifts,
            'report_data': report_data,
            'revenue': revenue,
            'shift_hours': shift_hours,
            'total_hours': round(total_hours, 2),
            'revenue_per_shift': round(revenue_per_shift, 2),
            'has_open_shifts': has_open_shifts,
            'show_report': True,
            'report_history': report_history,
            'today': today,
        }
        return render(request, 'shifts/end_of_shift_report.html', context)
    
    context = {
        'employees_with_shifts': employees_with_shifts,
        'has_open_shifts': has_open_shifts,
        'show_report': False,
        'report_history': report_history,
        'today': today,
    }
    return render(request, 'shifts/end_of_shift_report.html', context)

@login_required
@manager_or_admin_required
def report_history(request):
    """История отчетов конца смены"""
    reports = ShiftReport.objects.filter(created_by=request.user.employee)
    
    # Фильтрация по дате
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if date_from:
        reports = reports.filter(date__gte=date_from)
    if date_to:
        reports = reports.filter(date__lte=date_to)
    
    context = {
        'reports': reports,
        'date_from': date_from,
        'date_to': date_to,
    }
    return render(request, 'shifts/report_history.html', context)