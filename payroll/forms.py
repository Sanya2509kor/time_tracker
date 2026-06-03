from django import forms
from .models import Deduction
from employees.models import Employee
from datetime import datetime

# Список месяцев для выбора
MONTH_CHOICES = [
    (1, 'Январь'),
    (2, 'Февраль'),
    (3, 'Март'),
    (4, 'Апрель'),
    (5, 'Май'),
    (6, 'Июнь'),
    (7, 'Июль'),
    (8, 'Август'),
    (9, 'Сентябрь'),
    (10, 'Октябрь'),
    (11, 'Ноябрь'),
    (12, 'Декабрь'),
]

class DeductionForm(forms.ModelForm):
    month = forms.ChoiceField(
        choices=MONTH_CHOICES,
        label='Месяц списания',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    class Meta:
        model = Deduction
        fields = ['employee', 'amount', 'type', 'description', 'month', 'year']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'type': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Описание списания...'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'min': 2020, 'max': 2030}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Устанавливаем текущий месяц и год по умолчанию
        current_month = datetime.now().month
        current_year = datetime.now().year
        
        # Если это новая форма (не редактирование)
        if not self.instance.pk:
            self.fields['month'].initial = current_month
            self.fields['year'].initial = current_year
    
    def clean_month(self):
        """Преобразуем выбор месяца обратно в число"""
        month = self.cleaned_data.get('month')
        return int(month)