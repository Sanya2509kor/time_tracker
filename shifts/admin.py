from django.contrib import admin
from django.utils.html import format_html
from .models import Shift
from .models import ShiftReport

@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ['id', 'employee', 'date', 'start_time', 'end_time', 'hours_worked_display', 'earnings_display', 'is_closed', 'created_at']
    list_filter = ['is_closed', 'date', 'employee', 'created_at']
    search_fields = ['employee__first_name', 'employee__last_name', 'employee__user__username']
    list_editable = ['is_closed']
    readonly_fields = ['created_at', 'hours_worked_display', 'earnings_display']
    date_hierarchy = 'date'
    
    fieldsets = (
        ('Сотрудник', {
            'fields': ('employee',)
        }),
        ('Время работы', {
            'fields': ('date', 'start_time', 'end_time', 'is_closed')
        }),
        ('Расчет', {
            'fields': ('hours_worked_display', 'earnings_display'),
            'classes': ('collapse',)
        }),
        ('Системная информация', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def hours_worked_display(self, obj):
        if obj.is_closed:
            return f"{obj.hours_worked} ч."
        return "Смена не закрыта"
    hours_worked_display.short_description = 'Отработано часов'
    
    def earnings_display(self, obj):
        if obj.is_closed:
            return f"{obj.earnings} ₽"
        return "Смена не закрыта"
    earnings_display.short_description = 'Заработок'
    
    actions = ['close_selected_shifts']
    
    def close_selected_shifts(self, request, queryset):
        """Массовое закрытие смен"""
        from django.utils import timezone
        updated = 0
        for shift in queryset:
            if not shift.is_closed:
                shift.end_time = timezone.now().time()
                shift.is_closed = True
                shift.save()
                updated += 1
        self.message_user(request, f'Закрыто {updated} смен(а)')
    close_selected_shifts.short_description = 'Закрыть выбранные смены'




@admin.register(ShiftReport)
class ShiftReportAdmin(admin.ModelAdmin):
    list_display = ['date', 'created_by', 'revenue', 'shift_hours', 'employees_count', 'created_at', 'preview_image']
    list_filter = ['date', 'created_by', 'created_at']
    search_fields = ['created_by__first_name', 'created_by__last_name', 'created_by__username']
    readonly_fields = ['created_at', 'preview_image_display', 'report_data_display']
    date_hierarchy = 'date'
    
    def employees_count(self, obj):
        """Количество сотрудников в отчете"""
        if obj.data and 'employees' in obj.data:
            return len(obj.data['employees'])
        return 0
    employees_count.short_description = 'Сотрудников'
    employees_count.admin_order_field = 'data'
    
    def preview_image(self, obj):
        """Превью изображения в списке"""
        if obj.screenshot:
            return format_html('<img src="{}" width="50" height="50" style="border-radius: 5px; object-fit: cover;" />', obj.screenshot.url)
        return '-'
    preview_image.short_description = 'Превью'
    
    def preview_image_display(self, obj):
        """Превью изображения на странице редактирования"""
        if obj.screenshot:
            return format_html('<img src="{}" width="200" style="border-radius: 8px; margin: 10px 0;" />', obj.screenshot.url)
        return 'Нет изображения'
    preview_image_display.short_description = 'Скриншот отчета'
    
    def report_data_display(self, obj):
        """Отображение данных отчета в читаемом виде"""
        if not obj.data:
            return 'Нет данных'
        
        html = '<div style="background: #f5f5f5; padding: 10px; border-radius: 5px;">'
        html += f'<h4>Сводка:</h4>'
        html += f'<p><strong>Общая выручка:</strong> {obj.revenue} ₽</p>'
        html += f'<p><strong>Часы смены:</strong> {obj.shift_hours} ч.</p>'
        
        if 'total_hours' in obj.data:
            html += f'<p><strong>Всего отработано:</strong> {obj.data["total_hours"]} ч.</p>'
        
        if 'revenue_per_shift' in obj.data:
            html += f'<p><strong>Выручка за смену:</strong> {obj.data["revenue_per_shift"]} ₽</p>'
        
        if 'employees' in obj.data:
            html += '<h5>Распределение по сотрудникам:</h5>'
            html += '<table style="width: 100%; border-collapse: collapse;">'
            html += '<tr style="background: #e0e0e0;"><th style="padding: 5px;">Сотрудник</th><th style="padding: 5px;">Часы</th><th style="padding: 5px;">Выручка</th></tr>'
            for emp in obj.data['employees']:
                html += f'<tr><td style="padding: 5px; border-bottom: 1px solid #ddd;">{emp["employee_name"]}</td>'
                html += f'<td style="padding: 5px; border-bottom: 1px solid #ddd;">{emp["hours"]} ч.</td>'
                html += f'<td style="padding: 5px; border-bottom: 1px solid #ddd;">{emp["revenue"]} ₽</td></tr>'
            html += '</table>'
        
        html += '</div>'
        return format_html(html)
    report_data_display.short_description = 'Данные отчета'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('date', 'created_by', 'created_at')
        }),
        ('Финансовые показатели', {
            'fields': ('revenue', 'shift_hours')
        }),
        ('Данные и скриншот', {
            'fields': ('preview_image_display', 'report_data_display', 'screenshot'),
            'classes': ('wide',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        """Все поля только для чтения в админке"""
        if obj:  # При редактировании
            return self.readonly_fields + ['date', 'created_by', 'revenue', 'shift_hours', 'screenshot']
        return self.readonly_fields
    
    def has_add_permission(self, request):
        """Запрещаем добавление через админку"""
        return False
    
    def has_delete_permission(self, request, obj=None):
        """Разрешаем удаление"""
        return True
    
    def get_actions(self, request):
        """Добавляем дополнительные действия"""
        actions = super().get_actions(request)
        if 'delete_selected' in actions:
            from django.contrib.admin.actions import delete_selected
            actions['delete_selected'] = (delete_selected, 'delete_selected', 'Удалить выбранные')
        return actions
