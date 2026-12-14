def round_to_30_minutes(minutes):
    """
    Округление минут до 30 минут:
    - Меньше 15 минут → 0 минут
    - 15-44 минут → 30 минут  
    - 45-60 минут → 60 минут
    """
    remainder = minutes % 60
    
    if remainder == 0:
        return minutes
    elif remainder < 15:  # Меньше 15 минут - не округляем до 30
        return minutes - remainder  # Обнуляем минуты
    elif remainder <= 44:  # 15-44 минуты → 30 минут
        return minutes - remainder + 30
    else:  # 45-59 минут → 60 минут
        return minutes - remainder + 60