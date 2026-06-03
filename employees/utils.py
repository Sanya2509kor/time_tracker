# Утилиты для сотрудников
def send_credentials_email(employee, password):
    """
    Отправка email с логином и паролем новому сотруднику
    Нужно настроить email в settings.py
    """
    # from django.core.mail import send_mail
    # from django.conf import settings
    # 
    # subject = f'Доступ к системе учета рабочего времени'
    # message = f'''
    # Здравствуйте, {employee.get_full_name()}!
    # 
    # Вам создан доступ к системе учета рабочего времени.
    # 
    # Логин: {employee.user.username}
    # Пароль: {password}
    # 
    # Ссылка для входа: http://your-domain.com/login
    # 
    # Рекомендуем сменить пароль после первого входа.
    # '''
    # 
    # send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [employee.email])
    pass