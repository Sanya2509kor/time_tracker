from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime, date, timedelta, time
from decimal import Decimal
from django.db.models import Sum, Count, Q
from employees.models import Employee
from employees.decorators import manager_or_admin_required, admin_required
from .models import Shift, ShiftReport
from .forms import ShiftForm, DateRangeForm
from payroll.models import Deduction, SalaryPayment
import json
import base64
from django.core.files.base import ContentFile
from django.core.paginator import Paginator


@login_required
@manager_or_admin_required
def shift_list(request):
    """Список смен"""
    shifts = Shift.objects.all().select_related('employee').order_by('-date', '-start_time')
    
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


    # === Пагинация ===
    paginator = Paginator(shifts, 30)  # 30 смен на странице
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    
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
        'page_obj': page_obj,
        'shifts': shifts,  # Передаем оригинальный QuerySet, не shifts_data
        'employees': employees,
        'selected_employee': employee_id,
        'date_from': date_from,
        'date_to': date_to,
        'total_shifts': shifts.count(), # для информации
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
                # Получаем время из формы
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
            
            # Получаем дату и время из формы
            end_date_str = request.POST.get('end_date')
            end_time_str = request.POST.get('end_time')
            
            if end_date_str and end_time_str:
                try:
                    end_datetime = datetime.strptime(f"{end_date_str} {end_time_str}", '%Y-%m-%d %H:%M')
                    end_time = end_datetime.time()
                    end_date = end_datetime.date()
                    
                    shift_date = shift.date
                    
                    if end_date < shift_date:
                        messages.error(request, 'Дата окончания не может быть раньше даты начала смены!')
                        return redirect('shift_calendar')
                    
                    if end_date == shift_date and end_time <= shift.start_time:
                        messages.error(request, 'Время окончания не может быть раньше времени начала смены!')
                        return redirect('shift_calendar')
                    
                    today = timezone.localtime(timezone.now()).date()
                    if end_date > today + timedelta(days=1):
                        messages.error(request, 'Дата окончания не может быть позже завтрашнего дня!')
                        return redirect('shift_calendar')
                    
                    if end_date != shift_date:
                        if (end_date - shift_date).days > 1:
                            messages.error(request, 'Смена не может длиться более 24 часов!')
                            return redirect('shift_calendar')
                    
                except (ValueError, TypeError):
                    end_time = timezone.localtime(timezone.now()).time()
                    end_date = timezone.localtime(timezone.now()).date()
            else:
                end_time = timezone.localtime(timezone.now()).time()
                end_date = timezone.localtime(timezone.now()).date()
            
            shift.end_date = end_date
            shift.end_time = end_time
            shift.is_closed = True
            shift.save()
            
            hours = float(shift.hours_worked)
            messages.success(request, f'Смена закрыта для {shift.employee.get_full_name()}. Отработано: {hours:.2f} часов')
        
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
            shift = form.save(commit=False)
            
            # Если end_date не указан, устанавливаем равным date
            if not shift.end_date:
                shift.end_date = shift.date
            
            shift.save()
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
            shift = form.save(commit=False)
            if not shift.end_date:
                shift.end_date = shift.date
            shift.save()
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
    form = DateRangeForm(request.GET or None)
    
    # Если форма не отправлена — показываем текущий месяц по умолчанию
    if not request.GET or not form.is_valid():
        today = timezone.now().date()
        date_from = today.replace(day=1)  # первое число текущего месяца
        date_to = today
        form = DateRangeForm(initial={'date_from': date_from, 'date_to': date_to})
    else:
        date_from = form.cleaned_data.get('date_from')
        date_to = form.cleaned_data.get('date_to')

    employee = form.cleaned_data.get('employee') if form.is_valid() else None

    # Базовые запросы
    shifts_query = Shift.objects.filter(is_closed=True)
    deductions_query = Deduction.objects.all()
    payments_query = SalaryPayment.objects.all()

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

    # === Статистика по месяцам ===
    monthly_stats = []
    if date_from and date_to:
        # Можно улучшить через TruncMonth, но для простоты группируем в Python
        from collections import defaultdict
        stats_dict = defaultdict(lambda: {'earned': 0, 'deductions': 0, 'paid': 0})

        for shift in shifts_query:
            month_key = shift.date.strftime('%Y-%m')
            stats_dict[month_key]['earned'] += float(shift.earnings_cached or 0)

        for ded in deductions_query:
            month_key = ded.created_date.strftime('%Y-%m')
            stats_dict[month_key]['deductions'] += float(ded.amount or 0)

        for pay in payments_query:
            month_key = pay.payment_date.date().strftime('%Y-%m')
            stats_dict[month_key]['paid'] += float(pay.net_paid or 0)

        for key in sorted(stats_dict.keys()):
            data = stats_dict[key]
            monthly_stats.append({
                'month': datetime.strptime(key, '%Y-%m').strftime('%B %Y'),
                'earned': round(data['earned'], 2),
                'deductions': round(data['deductions'], 2),
                'paid': round(data['paid'], 2),
                'balance': round(data['earned'] - data['deductions'] - data['paid'], 2)
            })

    # Общие итоги
    total_earned = shifts_query.aggregate(total=Sum('earnings_cached'))['total'] or 0
    total_deductions = deductions_query.aggregate(total=Sum('amount'))['total'] or 0
    total_paid = payments_query.aggregate(total=Sum('net_paid'))['total'] or 0

    # Детализация по сотрудникам (как было)
    employees_data = []
    employees_list = [employee] if employee else Employee.objects.all()
    
    for emp in employees_list:
        emp_shifts = shifts_query.filter(employee=emp)
        emp_deductions = deductions_query.filter(employee=emp)
        emp_payments = payments_query.filter(employee=emp)
        
        emp_earned = emp_shifts.aggregate(total=Sum('earnings_cached'))['total'] or 0
        emp_deductions_sum = emp_deductions.aggregate(total=Sum('amount'))['total'] or 0
        emp_paid = emp_payments.aggregate(total=Sum('net_paid'))['total'] or 0
        
        if emp_earned > 0 or emp_deductions_sum > 0:
            employees_data.append({
                'employee': emp,
                'earned': round(float(emp_earned), 2),
                'deductions': round(float(emp_deductions_sum), 2),
                'paid': round(float(emp_paid), 2),
                'balance': round(float(emp_earned) - float(emp_deductions_sum) - float(emp_paid), 2),
                'shifts_count': emp_shifts.count()
            })

    context = {
        'form': form,
        'date_from': date_from,
        'date_to': date_to,
        'total_earned': round(float(total_earned), 2),
        'total_deductions': round(float(total_deductions), 2),
        'total_paid': round(float(total_paid), 2),
        'balance': round(float(total_earned) - float(total_deductions) - float(total_paid), 2),
        'employees_data': employees_data,
        'monthly_stats': monthly_stats,
        'employee': employee,
    }
    return render(request, 'shifts/financial_report.html', context)


@login_required
@manager_or_admin_required
def get_shift_time(request, shift_id):
    """Получение времени начала смены для отображения в модальном окне"""
    shift = get_object_or_404(Shift, id=shift_id)
    return JsonResponse({
        'start_time': shift.start_time.strftime('%H:%M') if shift.start_time else 'Не указано',
        'start_date': shift.date.strftime('%Y-%m-%d') if shift.date else 'Не указано',
    })


@login_required
@manager_or_admin_required
def end_of_shift_report(request):
    """Отчет конца смены с распределением выручки"""
    
    today = timezone.localtime(timezone.now()).date()
    
    # Получаем дату отчета из GET параметра
    report_date_str = request.GET.get('report_date')
    if report_date_str:
        try:
            report_date = datetime.strptime(report_date_str, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            report_date = today
    else:
        report_date = today
    
    # Проверяем, можно ли делать отчет за эту дату (не более 7 дней назад)
    days_diff = (today - report_date).days
    if days_diff > 7:
        messages.warning(request, f'Можно делать отчет только за последние 7 дней. Выбранная дата: {report_date.strftime("%d.%m.%Y")}')
        report_date = today
    
    # Проверяем открытые смены за выбранную дату
    has_open_shifts_on_date = Shift.objects.filter(
        date=report_date,
        is_closed=False
    ).exists()
    
    # Получаем всех сотрудников с закрытыми сменами за выбранную дату
    employees_with_shifts = Employee.objects.filter(
        shifts__date=report_date,
        shifts__is_closed=True
    ).distinct()
    
    # Получаем историю отчетов - ВСЕ отчеты (не только созданные текущим пользователем)
    if request.user.employee.is_admin or request.user.employee.is_manager:
        report_history = ShiftReport.objects.all()[:50]  # Все отчеты
    else:
        report_history = ShiftReport.objects.filter(created_by=request.user.employee)[:50]
    
    # Генерируем список доступных дат для отчета (последние 7 дней)
    available_dates = []
    for i in range(7):
        date_to_check = today - timedelta(days=i)
        has_shifts = Shift.objects.filter(
            date=date_to_check,
            is_closed=True
        ).exists()
        available_dates.append({
            'date': date_to_check,
            'has_shifts': has_shifts,
            'is_today': date_to_check == today
        })
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'save_screenshot':
            # Сохранение скриншота (код без изменений)
            screenshot_data = request.POST.get('screenshot')
            report_date_str = request.POST.get('report_date')
            revenue = request.POST.get('revenue')
            shift_hours = request.POST.get('shift_hours')
            report_data_json = request.POST.get('report_data')
            
            if screenshot_data and screenshot_data.startswith('data:image'):
                format, imgstr = screenshot_data.split(';base64,')
                ext = format.split('/')[-1]
                filename = f"reports/shift_report_{report_date_str}_{datetime.now().strftime('%H%M%S')}.{ext}"
                
                report = ShiftReport.objects.create(
                    date=report_date_str,
                    revenue=revenue,
                    shift_hours=shift_hours,
                    data=json.loads(report_data_json) if report_data_json else {},
                    created_by=request.user.employee
                )
                report.screenshot.save(filename, ContentFile(base64.b64decode(imgstr)))
                messages.success(request, 'Отчет сохранен в историю!')
            
            return redirect(f'{request.path}?report_date={report_date_str}')
        
        # Обычная обработка отчета
        selected_employees = request.POST.getlist('selected_employees')
        revenue = request.POST.get('revenue')
        shift_hours = request.POST.get('shift_hours', 12)
        
        if not selected_employees:
            messages.error(request, 'Выберите хотя бы одного сотрудника')
            return redirect(f'{request.path}?report_date={report_date}')
        
        if not revenue:
            messages.error(request, 'Введите выручку за день')
            return redirect(f'{request.path}?report_date={report_date}')
        
        try:
            revenue = float(revenue)
            shift_hours = float(shift_hours)
        except ValueError:
            messages.error(request, 'Неверный формат чисел')
            return redirect(f'{request.path}?report_date={report_date}')
        
        # Получаем выбранных сотрудников
        employees = Employee.objects.filter(id__in=selected_employees)
        
        # Собираем данные по часам работы за выбранную дату
        employee_hours = []
        total_hours = 0
        
        for employee in employees:
            shifts = Shift.objects.filter(
                employee=employee,
                date=report_date,
                is_closed=True
            )
            
            hours = sum([float(s.hours_worked) for s in shifts])
            employee_hours.append({
                'employee_id': employee.id,
                'employee_name': employee.get_full_name(),
                'hourly_rate': float(employee.hourly_rate),
                'hours': hours
            })
            total_hours += hours
        
        if total_hours == 0:
            messages.error(request, f'У выбранных сотрудников нет отработанных часов за {report_date.strftime("%d.%m.%Y")}')
            return redirect(f'{request.path}?report_date={report_date}')
        
        # Рассчитываем выручку
        revenue_per_shift = (revenue * shift_hours) / total_hours if total_hours > 0 else 0
        
        report_data = []
        for item in employee_hours:
            revenue_per_employee = (item['hours'] * revenue_per_shift) / shift_hours if shift_hours > 0 else 0
            
            report_data.append({
                'employee_name': item['employee_name'],
                'hourly_rate': item['hourly_rate'],
                'hours': round(item['hours'], 2),
                'revenue': round(revenue_per_employee, 2),
                'percentage': round((item['hours'] / total_hours) * 100, 1) if total_hours > 0 else 0
            })
        
        report_data.sort(key=lambda x: x['revenue'], reverse=True)
        
        # Сохраняем отчет в историю
        report_save_data = {
            'employees': report_data,
            'total_hours': total_hours,
            'revenue_per_shift': revenue_per_shift
        }
        
        ShiftReport.objects.create(
            date=report_date,
            revenue=revenue,
            shift_hours=shift_hours,
            data=report_save_data,
            created_by=request.user.employee
        )
        messages.success(request, f'Отчет за {report_date.strftime("%d.%m.%Y")} сохранен в историю!')
        
        context = {
            'employees_with_shifts': employees_with_shifts,
            'report_data': report_data,
            'revenue': revenue,
            'shift_hours': shift_hours,
            'total_hours': round(total_hours, 2),
            'revenue_per_shift': round(revenue_per_shift, 2),
            'has_open_shifts': has_open_shifts_on_date,
            'show_report': True,
            'report_history': report_history,
            'report_date': report_date,
            'today': today,
            'available_dates': available_dates,
        }
        return render(request, 'shifts/end_of_shift_report.html', context)
    
    context = {
        'employees_with_shifts': employees_with_shifts,
        'has_open_shifts': has_open_shifts_on_date,
        'show_report': False,
        'report_history': report_history,
        'report_date': report_date,
        'today': today,
        'available_dates': available_dates,
    }
    return render(request, 'shifts/end_of_shift_report.html', context)

@login_required
@manager_or_admin_required
def report_history(request):
    """История отчетов конца смены - доступна всем администраторам и управляющим"""
    
    # Для администраторов и управляющих - показываем ВСЕ отчеты
    if request.user.employee.is_admin or request.user.employee.is_manager:
        reports = ShiftReport.objects.all()
    else:
        # Для обычных сотрудников - только их отчеты
        reports = ShiftReport.objects.filter(created_by=request.user.employee)
    
    # Фильтрация по дате
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    created_by_id = request.GET.get('created_by')  # Фильтр по автору
    
    if date_from:
        reports = reports.filter(date__gte=date_from)
    if date_to:
        reports = reports.filter(date__lte=date_to)
    if created_by_id and (request.user.employee.is_admin or request.user.employee.is_manager):
        reports = reports.filter(created_by_id=created_by_id)
    
    # Сортируем по дате (новые сверху)
    reports = reports.order_by('-date', '-created_at')
    
    # Получаем список авторов для фильтра (только для админов и менеджеров)
    authors = []
    if request.user.employee.is_admin or request.user.employee.is_manager:
        authors = Employee.objects.filter(
            id__in=ShiftReport.objects.values_list('created_by', flat=True).distinct()
        )
    
    context = {
        'reports': reports,
        'date_from': date_from,
        'date_to': date_to,
        'authors': authors,
        'selected_author': created_by_id,
        'is_admin_or_manager': request.user.employee.is_admin or request.user.employee.is_manager,
    }
    return render(request, 'shifts/report_history.html', context)


from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from employees.decorators import manager_or_admin_required
from .models import ShiftReport

@login_required
@manager_or_admin_required
def get_report_data(request, report_id):
    """Получение данных отчета для AJAX запроса"""
    try:
        # Администраторы и управляющие могут видеть любые отчеты
        if request.user.employee.is_admin or request.user.employee.is_manager:
            report = ShiftReport.objects.get(id=report_id)
        else:
            # Обычные сотрудники видят только свои отчеты
            report = ShiftReport.objects.get(id=report_id, created_by=request.user.employee)
        
        # Получаем данные из отчета
        report_data = report.data if report.data else {}
        
        # Формируем ответ
        response_data = {
            'success': True,
            'report': {
                'id': report.id,
                'date': report.date.strftime('%d.%m.%Y'),
                'revenue': float(report.revenue),
                'shift_hours': float(report.shift_hours),
                'total_hours': float(report_data.get('total_hours', 0)),
                'revenue_per_shift': float(report_data.get('revenue_per_shift', 0)),
                'employees': report_data.get('employees', []),
                'created_at': report.created_at.strftime('%d.%m.%Y %H:%M:%S'),
                'created_by': report.created_by.get_full_name(),
                'created_by_id': report.created_by.id,
            }
        }
        
        return JsonResponse(response_data)
        
    except ShiftReport.DoesNotExist:
        return JsonResponse({
            'success': False, 
            'error': f'Отчет с ID {report_id} не найден'
        }, status=404)
    except Exception as e:
        import traceback
        print(f"Error in get_report_data: {str(e)}")
        print(traceback.format_exc())
        return JsonResponse({
            'success': False, 
            'error': str(e)
        }, status=500)



from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

@login_required
@manager_or_admin_required
@require_http_methods(["POST"])
@csrf_exempt
def ajax_open_shift(request):
    """AJAX endpoint для открытия смены без перезагрузки страницы"""
    try:
        data = json.loads(request.body)
        employee_id = data.get('employee_id')
        shift_date_str = data.get('date')
        start_time_str = data.get('start_time')
        
        employee = get_object_or_404(Employee, id=employee_id)
        shift_date = datetime.strptime(shift_date_str, '%Y-%m-%d').date()
        today = timezone.localtime(timezone.now()).date()
        
        # Проверяем, можно ли открыть смену только на сегодня
        if shift_date != today:
            return JsonResponse({
                'success': False,
                'error': f'Нельзя открыть смену на {shift_date.strftime("%d.%m.%Y")}. Смены можно открывать только на сегодняшний день.'
            }, status=400)
        
        # Проверяем существующую открытую смену
        existing_shift = Shift.objects.filter(
            employee=employee,
            date=shift_date,
            is_closed=False
        ).first()
        
        if existing_shift:
            return JsonResponse({
                'success': False,
                'error': f'У {employee.get_full_name()} уже есть открытая смена'
            }, status=400)
        
        # Получаем время
        if start_time_str:
            start_time = datetime.strptime(start_time_str, '%H:%M').time()
        else:
            start_time = timezone.localtime(timezone.now()).time()
        
        shift = Shift.objects.create(
            employee=employee,
            date=shift_date,
            start_time=start_time
        )
        
        return JsonResponse({
            'success': True,
            'message': f'Смена открыта для {employee.get_full_name()} в {start_time.strftime("%H:%M")}',
            'shift_id': shift.id,
            'start_time': start_time.strftime('%H:%M'),
            'employee_id': employee_id,
            'date': shift_date_str
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required
@manager_or_admin_required
@require_http_methods(["POST"])
@csrf_exempt
def ajax_close_shift(request):
    """AJAX endpoint для закрытия смены без перезагрузки страницы"""
    try:
        data = json.loads(request.body)
        shift_id = data.get('shift_id')
        end_date_str = data.get('end_date')
        end_time_str = data.get('end_time')
        
        shift = get_object_or_404(Shift, id=shift_id)
        
        # Проверяем, не закрыта ли уже смена
        if shift.is_closed:
            return JsonResponse({
                'success': False,
                'error': 'Эта смена уже закрыта'
            }, status=400)
        
        # Получаем дату и время
        if end_date_str and end_time_str:
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            end_time = datetime.strptime(end_time_str, '%H:%M').time()
            
            shift_date = shift.date
            
            # Валидация
            if end_date < shift_date:
                return JsonResponse({
                    'success': False,
                    'error': 'Дата окончания не может быть раньше даты начала смены!'
                }, status=400)
            
            if end_date == shift_date and end_time <= shift.start_time:
                return JsonResponse({
                    'success': False,
                    'error': 'Время окончания не может быть раньше времени начала смены!'
                }, status=400)
            
            today = timezone.localtime(timezone.now()).date()
            if end_date > today + timedelta(days=1):
                return JsonResponse({
                    'success': False,
                    'error': 'Дата окончания не может быть позже завтрашнего дня!'
                }, status=400)
            
            shift.end_date = end_date
            shift.end_time = end_time
        else:
            shift.end_time = timezone.localtime(timezone.now()).time()
            shift.end_date = timezone.localtime(timezone.now()).date()
        
        shift.is_closed = True
        shift.save()
        
        hours = float(shift.hours_worked)
        
        return JsonResponse({
            'success': True,
            'message': f'Смена закрыта для {shift.employee.get_full_name()}. Отработано: {hours:.2f} часов',
            'shift_id': shift_id,
            'employee_id': shift.employee.id,
            'date': shift.date.strftime('%Y-%m-%d'),
            'hours_worked': hours,
            'earnings': float(shift.earnings)
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required
@manager_or_admin_required
def ajax_get_shift_time(request, shift_id):
    """AJAX получение времени начала смены"""
    try:
        shift = get_object_or_404(Shift, id=shift_id)
        return JsonResponse({
            'success': True,
            'start_time': shift.start_time.strftime('%H:%M') if shift.start_time else 'Не указано',
            'start_date': shift.date.strftime('%Y-%m-%d') if shift.date else 'Не указано',
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)