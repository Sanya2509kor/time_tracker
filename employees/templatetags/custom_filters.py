from django import template

register = template.Library()

@register.filter
def sum_attribute(queryset, attribute):
    """Суммирует значения атрибута в queryset"""
    total = 0
    for item in queryset:
        # Поддерживаем вложенные атрибуты через точку
        attrs = attribute.split('.')
        value = item
        for attr in attrs:
            if hasattr(value, attr):
                value = getattr(value, attr)
            elif isinstance(value, dict):
                value = value.get(attr, 0)
            else:
                value = 0
                break
        try:
            total += float(value)
        except (TypeError, ValueError):
            pass
    return total

@register.filter
def avg_attribute(queryset, attribute):
    """Среднее значение атрибута в queryset"""
    if not queryset:
        return 0
    total = sum_attribute(queryset, attribute)
    count = len(queryset)
    return total / count if count > 0 else 0

@register.filter
def get_item(dictionary, key):
    """Получение значения из словаря по ключу"""
    return dictionary.get(key)