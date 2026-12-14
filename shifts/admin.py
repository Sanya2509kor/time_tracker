from django.contrib import admin
from django.utils.html import format_html
from .models import Shift
from .models import ShiftReport

@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ['id', 'employee', 'date', 'start_time', 'end_date', 'end_time', 'hours_worked_display', 'earnings_display', 'is_closed', 'created_at']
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
            'fields': ('date', 'start_time', 'end_date', 'end_time', 'is_closed')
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
    list_display = ['date', 'created_by', 'revenue', 'shift_hours', 'created_at']
    list_filter = ['date', 'created_by', 'created_at']
    search_fields = ['created_by__first_name', 'created_by__last_name']
    readonly_fields = ['date', 'created_by', 'revenue', 'shift_hours', 'data', 'screenshot', 'created_at']
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        """Разрешаем просмотр, но не редактирование"""
        return True
    
    def has_delete_permission(self, request, obj=None):
        return True
    
    def get_readonly_fields(self, request, obj=None):
        """Все поля только для чтения"""
        return [f.name for f in self.model._meta.fields]