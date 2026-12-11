from django.contrib import admin
from django.utils.html import format_html
from .models import Deduction, SalaryPayment

@admin.register(Deduction)
class DeductionAdmin(admin.ModelAdmin):
    list_display = ['id', 'employee', 'type_colored', 'amount_colored', 'description_short', 'month', 'year', 'created_date']
    list_filter = ['type', 'month', 'year', 'created_date', 'employee']
    search_fields = ['employee__first_name', 'employee__last_name', 'description']
    # Убираем list_editable, так как поля не в list_display
    date_hierarchy = 'created_date'
    
    fieldsets = (
        ('Сотрудник', {
            'fields': ('employee',)
        }),
        ('Информация о списании', {
            'fields': ('type', 'amount', 'description')
        }),
        ('Период', {
            'fields': ('month', 'year')
        }),
        # ('Системная информация', {
        #     'fields': ('created_date',),
        #     'classes': ('collapse',)
        # }),
    )
    
    def type_colored(self, obj):
        colors = {
            'advance': 'blue',
            'penalty': 'red',
            'material': 'orange',
            'other': 'gray'
        }
        color = colors.get(obj.type, 'black')
        type_names = {
            'advance': 'Аванс',
            'penalty': 'Штраф/Списание',
            'material': 'Материальный ущерб',
            'other': 'Прочее'
        }
        return format_html('<span style="color: {};">{}</span>', color, type_names.get(obj.type, obj.type))
    type_colored.short_description = 'Тип'
    
    def amount_colored(self, obj):
        return format_html('<span style="color: red; font-weight: bold;">-{} ₽</span>', obj.amount)
    amount_colored.short_description = 'Сумма'
    
    def description_short(self, obj):
        return obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
    description_short.short_description = 'Описание'
    
    actions = ['delete_selected_deductions']
    
    def delete_selected_deductions(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f'Удалено {count} списаний')
    delete_selected_deductions.short_description = 'Удалить выбранные списания'

@admin.register(SalaryPayment)
class SalaryPaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'employee', 'period', 'total_earned_colored', 'total_deductions_colored', 'net_paid_colored', 'payment_date']
    list_filter = ['year', 'month', 'payment_date', 'employee']
    search_fields = ['employee__first_name', 'employee__last_name']
    readonly_fields = ['payment_date']
    date_hierarchy = 'payment_date'
    
    fieldsets = (
        ('Сотрудник', {
            'fields': ('employee',)
        }),
        ('Период', {
            'fields': ('year', 'month')
        }),
        ('Финансы', {
            'fields': ('total_earned', 'total_deductions', 'net_paid')
        }),
        ('Системная информация', {
            'fields': ('payment_date',),
            'classes': ('collapse',)
        }),
    )
    
    def period(self, obj):
        return f"{obj.month}.{obj.year}"
    period.short_description = 'Период'
    period.admin_order_field = 'year'
    
    def total_earned_colored(self, obj):
        return format_html('<span style="color: green;">{} ₽</span>', obj.total_earned)
    total_earned_colored.short_description = 'Начислено'
    
    def total_deductions_colored(self, obj):
        return format_html('<span style="color: red;">{} ₽</span>', obj.total_deductions)
    total_deductions_colored.short_description = 'Списано'
    
    def net_paid_colored(self, obj):
        return format_html('<span style="color: blue; font-weight: bold;">{} ₽</span>', obj.net_paid)
    net_paid_colored.short_description = 'Выдано'
    
    actions = ['delete_selected_payments']
    
    def delete_selected_payments(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f'Удалено {count} выплат')
    delete_selected_payments.short_description = 'Удалить выбранные выплаты'