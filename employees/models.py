from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee')
    first_name = models.CharField('Имя', max_length=50)
    last_name = models.CharField('Фамилия', max_length=50)
    hourly_rate = models.DecimalField('Текущая ставка в час (руб)', max_digits=8, decimal_places=2, default=0)
    is_manager = models.BooleanField('Администратор', default=False)
    is_admin = models.BooleanField('Управляющий', default=False)
    phone = models.CharField('Телефон', max_length=20, blank=True, null=True)
    email = models.EmailField('Email', blank=True, null=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    calendar_days = models.IntegerField('Дней в календаре', default=3,
        choices=[
            (1, '1 день (только сегодня)'),
            (3, '3 дня (вчера, сегодня, завтра)'),
            (7, 'Неделя (7 дней)'),
            (14, '2 недели (14 дней)'),
            (30, 'Месяц (30 дней)'),
        ]
    )
    
    
    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.last_name} {self.first_name}"
    
    def get_full_name(self):
        return f"{self.last_name} {self.first_name}"
    
    def get_role(self):
        if self.is_admin:
            return 'Управляющий'
        elif self.is_manager:
            return 'Администратор'
        else:
            return 'Сотрудник'
    
    def get_rate_at_date(self, target_date):
        """Получить ставку на конкретную дату"""
        rate_history = self.rate_history.filter(date__lte=target_date).order_by('-date').first()
        if rate_history:
            return rate_history.hourly_rate
        return self.hourly_rate

class HourlyRateHistory(models.Model):
    """История изменения ставок"""
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='rate_history', verbose_name='Сотрудник')
    hourly_rate = models.DecimalField('Ставка в час (руб)', max_digits=8, decimal_places=2)
    date = models.DateField('Дата изменения', default=timezone.localdate)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='changed_rates', verbose_name='Кто изменил')
    
    class Meta:
        verbose_name = 'История ставки'
        verbose_name_plural = 'История ставок'
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.employee.get_full_name()} - {self.hourly_rate} ₽/час (с {self.date})"