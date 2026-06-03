from django.db import models
from employees.models import Employee
import datetime  # <-- Импортируем модуль целиком

class Deduction(models.Model):
    DEDUCTION_TYPES = [
        ('advance', 'Аванс'),
        ('penalty', 'Штраф/Списание'),
        ('other', 'Прочее'),
    ]
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='deductions', verbose_name='Сотрудник')
    amount = models.DecimalField('Сумма', max_digits=8, decimal_places=2)
    type = models.CharField('Тип', max_length=20, choices=DEDUCTION_TYPES)
    description = models.TextField('Описание', blank=True)
    created_date = models.DateField('Дата', auto_now_add=True)  # Переименовали поле
    month = models.IntegerField('Месяц', default=datetime.date.today().month)  # Используем datetime.date
    year = models.IntegerField('Год', default=datetime.date.today().year)
    
    class Meta:
        verbose_name = 'Списание'
        verbose_name_plural = 'Списания'
        ordering = ['-created_date']
    
    def __str__(self):
        return f"{self.employee.get_full_name()} - {self.get_type_display()}: {self.amount} руб."

class SalaryPayment(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='payments', verbose_name='Сотрудник')
    month = models.IntegerField('Месяц')
    year = models.IntegerField('Год')
    total_earned = models.DecimalField('Начислено', max_digits=10, decimal_places=2)
    total_deductions = models.DecimalField('Списано', max_digits=10, decimal_places=2)
    net_paid = models.DecimalField('Выдано', max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField('Дата выплаты', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Выплата зарплаты'
        verbose_name_plural = 'Выплаты зарплаты'
        ordering = ['-payment_date']
        unique_together = ['employee', 'year', 'month']
    
    def __str__(self):
        return f"{self.employee.get_full_name()} - {self.month}.{self.year}: {self.net_paid} руб."