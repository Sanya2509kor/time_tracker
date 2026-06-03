from django import forms
from django.contrib.auth.models import User
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'hourly_rate', 'is_manager', 'is_admin', 'phone',]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'hourly_rate': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True}),
            'is_manager': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_admin': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'required': False}),
            # 'email': forms.EmailInput(attrs={'class': 'form-control', 'required': False}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # self.fields['email'].required = False
        self.fields['phone'].required = False
        
        # Добавляем предупреждение об изменении ставки
        if self.instance and self.instance.pk:
            old_rate = self.instance.hourly_rate
            self.fields['hourly_rate'].help_text = f'Текущая ставка: {old_rate} ₽/час. При изменении ставки, старые смены пересчитаны не будут.'

class UserCreateForm(forms.Form):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control', 'required': True}), label='Логин')
    # email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'required': False}), required=False)
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'required': True}), label='Пароль')
    password_confirm = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'required': True}), label='Подтвердите пароль')
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError('Пароли не совпадают')
        
        username = cleaned_data.get('username')
        if username and User.objects.filter(username=username).exists():
            raise forms.ValidationError('Пользователь с таким логином уже существует')
        
        return cleaned_data