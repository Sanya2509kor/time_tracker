from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
from .models import Employee, HourlyRateHistory

class EmployeeInline(admin.StackedInline):
    model = Employee
    can_delete = False
    verbose_name_plural = 'Профиль сотрудника'
    fieldsets = (
        ('Личная информация', {
            'fields': ('first_name', 'last_name', 'phone', 'email')
        }),
        ('Рабочая информация', {
            'fields': ('hourly_rate', 'is_manager', 'is_admin', 'calendar_days')
        }),
    )

class CustomUserAdmin(UserAdmin):
    inlines = [EmployeeInline]
    list_display = ['username', 'email', 'first_name', 'last_name', 'get_role', 'is_staff']
    list_filter = ['is_staff', 'is_superuser', 'is_active']
    search_fields = ['username', 'first_name', 'last_name', 'email']
    
    def get_role(self, obj):
        if hasattr(obj, 'employee'):
            if obj.employee.is_admin:
                return 'Управляющий'
            elif obj.employee.is_manager:
                return 'Администратор'
            else:
                return 'Сотрудник'
        return '-'
    get_role.short_description = 'Роль'

# Перерегистрируем User модель
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)



# В employees/admin.py добавьте этот класс перед EmployeeAdmin:

class HourlyRateHistoryInline(admin.TabularInline):
    model = HourlyRateHistory
    extra = 0
    fields = ['hourly_rate', 'date', 'changed_by']
    readonly_fields = ['date', 'changed_by']
    can_delete = True
    show_change_link = True
    verbose_name = 'История ставки'
    verbose_name_plural = 'История изменения ставок'
    
    def has_add_permission(self, request, obj=None):
        return False  # Запрещаем добавление через inline, только через сохранение сотрудника

# Затем обновите EmployeeAdmin, добавив inlines:

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    inlines = [HourlyRateHistoryInline]  # Добавьте эту строку
    list_display = ['last_name', 'first_name', 'hourly_rate', 'is_manager', 'is_admin', 'phone', 'email']
    list_filter = ['is_manager', 'is_admin', 'created_at']
    search_fields = ['first_name', 'last_name', 'phone', 'email']
    list_editable = ['hourly_rate', 'is_manager', 'is_admin']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Личная информация', {
            'fields': ('first_name', 'last_name', 'phone', 'email', 'user')
        }),
        ('Рабочая информация', {
            'fields': ('hourly_rate', 'is_manager', 'is_admin')
        }),
        ('Системная информация', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        """При сохранении сотрудника через админку"""
        if change and 'hourly_rate' in form.changed_data:
            # Получаем старую ставку
            old_rate = Employee.objects.get(pk=obj.pk).hourly_rate
            new_rate = obj.hourly_rate
            
            # Сохраняем историю изменения
            HourlyRateHistory.objects.create(
                employee=obj,
                hourly_rate=new_rate,
                date=obj.created_at.date() if obj.created_at else None,
                changed_by=request.user
            )
        super().save_model(request, obj, form, change)
        

@admin.register(HourlyRateHistory)
class HourlyRateHistoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'employee_link', 'hourly_rate_colored', 'date', 'changed_by_link', 'created_at']
    list_filter = ['date', 'employee', 'changed_by']
    search_fields = ['employee__first_name', 'employee__last_name', 'changed_by__username']
    readonly_fields = ['created_at']
    date_hierarchy = 'date'
    
    fieldsets = (
        ('Сотрудник', {
            'fields': ('employee',)
        }),
        ('Информация о ставке', {
            'fields': ('hourly_rate', 'date')
        }),
        ('Кто изменил', {
            'fields': ('changed_by',)
        }),
        ('Системная информация', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def employee_link(self, obj):
        from django.urls import reverse
        from django.utils.html import format_html
        
        url = reverse('admin:employees_employee_change', args=[obj.employee.id])
        return format_html('<a href="{}">{}</a>', url, obj.employee.get_full_name())
    employee_link.short_description = 'Сотрудник'
    
    def hourly_rate_colored(self, obj):
        return format_html('<span style="color: green; font-weight: bold;">{} ₽/час</span>', obj.hourly_rate)
    hourly_rate_colored.short_description = 'Ставка'
    
    def changed_by_link(self, obj):
        if obj.changed_by:
            from django.urls import reverse
            from django.utils.html import format_html
            
            url = reverse('admin:auth_user_change', args=[obj.changed_by.id])
            return format_html('<a href="{}">{}</a>', url, obj.changed_by.get_full_name() or obj.changed_by.username)
        return '-'
    changed_by_link.short_description = 'Кто изменил'
    
    actions = ['delete_selected_history']
    
    def delete_selected_history(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f'Удалено {count} записей истории')
    delete_selected_history.short_description = 'Удалить выбранные записи истории'