from django import forms
from .models import Shift
from employees.models import Employee
from django.utils import timezone

class ShiftForm(forms.ModelForm):
    class Meta:
        model = Shift
        fields = ['employee', 'date', 'end_date', 'start_time', 'end_time', 'is_closed']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'is_closed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'date': 'Дата начала',
            'end_date': 'Дата окончания',
            'start_time': 'Время начала',
            'end_time': 'Время окончания',
            'is_closed': 'Смена закрыта',
        }
        help_texts = {
            'end_date': 'Если смена перешла на следующий день, укажите дату окончания',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Устанавливаем дату по умолчанию
        if not self.instance.pk:
            self.fields['date'].initial = timezone.localdate()
            self.fields['end_date'].initial = timezone.localdate()
        # Делаем поля необязательными для начального отображения
        self.fields['end_date'].required = False
        self.fields['start_time'].required = False
        self.fields['end_time'].required = False
    
    def clean(self):
        cleaned_data = super().clean()
        date = cleaned_data.get('date')
        end_date = cleaned_data.get('end_date')
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        
        # Если end_date не указан, используем date
        if not end_date:
            cleaned_data['end_date'] = date
        
        # Валидация дат
        if date and end_date and end_date < date:
            self.add_error('end_date', 'Дата окончания не может быть раньше даты начала')
        
        # Валидация времени
        if start_time and end_time and date and end_date:
            from datetime import datetime, timedelta
            start_datetime = datetime.combine(date, start_time)
            end_datetime = datetime.combine(end_date, end_time)
            
            if end_datetime <= start_datetime:
                self.add_error('end_time', 'Время окончания должно быть позже времени начала')
        
        return cleaned_data


class DateRangeForm(forms.Form):
    """Форма для выбора периода"""
    date_from = forms.DateField(
        label='Дата от',
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        required=False
    )
    date_to = forms.DateField(
        label='Дата до',
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        required=False
    )
    employee = forms.ModelChoiceField(
        label='Сотрудник',
        queryset=Employee.objects.all(),
        required=False,
        empty_label='Все сотрудники',
        widget=forms.Select(attrs={'class': 'form-select'})
    )