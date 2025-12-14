"""
Утилиты для демонстрации работы с настройками проекта.
Раздел 3.3.6: Доступ к настройкам проекта из программного кода
"""

from django.conf import settings

def get_site_info():
    """
    Пример доступа к настройкам проекта из кода.
    Раздел 3.3.6
    """
    return {
        'name': getattr(settings, 'SITE_NAME', 'Сайт'),
        'description': getattr(settings, 'SITE_DESCRIPTION', ''),
        'debug': settings.DEBUG,
        'language': settings.LANGUAGE_CODE,
        'timezone': settings.TIME_ZONE,
        'max_ads_per_user': getattr(settings, 'MAX_ADS_PER_USER', 5),
        'default_charset': settings.DEFAULT_CHARSET,
    }

def check_database_config():
    """
    Проверяет конфигурацию баз данных.
    """
    databases = getattr(settings, 'DATABASES', {})
    return {
        'total_databases': len(databases),
        'default_db': databases.get('default', {}).get('ENGINE', 'Не указан'),
        'routers': getattr(settings, 'DATABASE_ROUTERS', []),
    }

def get_middleware_info():
    """
    Возвращает информацию о посредниках.
    """
    return {
        'middleware_count': len(settings.MIDDLEWARE),
        'has_security': 'SecurityMiddleware' in str(settings.MIDDLEWARE),
        'has_auth': 'AuthenticationMiddleware' in str(settings.MIDDLEWARE),
        'has_sessions': 'SessionMiddleware' in str(settings.MIDDLEWARE),
    }
