from django.db import models
from employees.models import Employee
from django.utils import timezone
from datetime import datetime, timedelta
from decimal import Decimal
from .utils import round_to_30_minutes

class Shift(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='shifts', verbose_name='Сотрудник')
    date = models.DateField('Дата начала', default=timezone.localdate)
    end_date = models.DateField('Дата окончания', null=True, blank=True, help_text='Если смена перешла на следующий день')
    start_time = models.TimeField('Время начала', null=True, blank=True)
    end_time = models.TimeField('Время окончания', null=True, blank=True)
    is_closed = models.BooleanField('Смена закрыта', default=False)
    created_at = models.DateTimeField('Создана', auto_now_add=True)
    hourly_rate_at_time = models.DecimalField('Ставка на момент смены', max_digits=8, decimal_places=2, null=True, blank=True)
    hours_cached = models.DecimalField('Часы (кэш)', max_digits=8, decimal_places=2, null=True, blank=True)
    earnings_cached = models.DecimalField('Заработок (кэш)', max_digits=10, decimal_places=2, null=True, blank=True)
    
    class Meta:
        verbose_name = 'Смена'
        verbose_name_plural = 'Смены'
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.employee.get_full_name()} - {self.date}"
    
    def save(self, *args, **kwargs):
        # Если end_date не указан, используем date
        if not self.end_date:
            self.end_date = self.date
        
        # При сохранении закрытой смены, фиксируем все расчеты
        if self.is_closed and self.start_time and self.end_time:
            # Рассчитываем часы с учетом возможного перехода на следующий день
            try:
                start = datetime.combine(self.date, self.start_time)
                end = datetime.combine(self.end_date, self.end_time)
                
                # Если время окончания меньше времени начала, значит смена перешла на следующий день
                if end < start:
                    end = datetime.combine(self.end_date + timedelta(days=1), self.end_time)
                
                delta = end - start
                minutes = delta.total_seconds() / 60
                
                if minutes >= 1:
                    rounded_minutes = round_to_30_minutes(minutes)
                    hours = Decimal(str(round(rounded_minutes / 60, 2)))
                    self.hours_cached = hours
                else:
                    self.hours_cached = Decimal('0.00')
                
                # Сохраняем ставку, если еще не сохранена
                if not self.hourly_rate_at_time:
                    self.hourly_rate_at_time = self.employee.get_rate_at_date(self.date)
                
                # Сохраняем заработок в кэш
                if self.hourly_rate_at_time:
                    self.earnings_cached = self.hours_cached * Decimal(str(self.hourly_rate_at_time))
                else:
                    self.earnings_cached = Decimal('0.00')
                    
            except Exception as e:
                print(f"Ошибка расчета: {e}")
                self.hours_cached = Decimal('0.00')
                self.earnings_cached = Decimal('0.00')
        
        super().save(*args, **kwargs)
    
    @property
    def hours_worked(self):
        """Отработанные часы (из кэша или расчет)"""
        if self.hours_cached is not None:
            return self.hours_cached
        return Decimal('0.00')
    
    @property
    def earnings(self):
        """Заработок (из кэша или расчет)"""
        if self.earnings_cached is not None:
            return self.earnings_cached
        return Decimal('0.00')
    
    @property
    def hours_worked_display(self):
        """Отображение отработанных часов с округлением"""
        hours = float(self.hours_worked)
        if hours == 0:
            return "0 ч."
        return f"{hours:.2f} ч."


class ShiftReport(models.Model):
    date = models.DateField()
    revenue = models.DecimalField(max_digits=10, decimal_places=2)
    shift_hours = models.DecimalField(max_digits=5, decimal_places=2)
    data = models.JSONField(default=dict)  # Добавьте default=dict
    screenshot = models.ImageField(upload_to='reports/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey('employees.Employee', on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = 'Отчет'
        verbose_name_plural = 'Отчеты'
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"Отчет от {self.date} - {self.revenue} ₽"
    
    def save(self, *args, **kwargs):
        # Убеждаемся, что data не пустой
        if not self.data:
            self.data = {'employees': [], 'total_hours': 0, 'revenue_per_shift': 0}
        super().save(*args, **kwargs)