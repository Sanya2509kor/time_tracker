from django import forms
from .models import Shift
from employees.models import Employee

class ShiftForm(forms.ModelForm):
    class Meta:
        model = Shift
        fields = ['employee', 'start_time', 'end_time', 'is_closed']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-select'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'is_closed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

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