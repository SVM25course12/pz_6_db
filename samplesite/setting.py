"""
Django settings for samplesite project.
Глава 3: Создание и настройка проекта
"""

from pathlib import Path
import os
from django.core.management.utils import get_random_secret_key

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# ==================== Безопасная загрузка переменных окружения ====================

# Попытка загрузить из .env файла
try:
    from dotenv import load_dotenv
    load_dotenv(BASE_DIR / '.env')
except ImportError:
    pass  # dotenv не установлен

# ==================== 3.3.1 Основные настройки ====================

# Секретный ключ из переменных окружения или случайная генерация
SECRET_KEY = os.getenv('SECRET_KEY', get_random_secret_key())

# Режим отладки (по умолчанию False для безопасности)
DEBUG = os.getenv('DEBUG', 'False').lower() in ('true', '1', 't')

# Разрешенные хосты из переменных окружения
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

ROOT_URLCONF = 'samplesite.urls'

DEFAULT_CHARSET = 'utf-8'

# ==================== 3.3.7 Собственные настройки ====================
# Несекретные настройки, можно хранить в коде
SITE_NAME = "Доска объявлений"
SITE_DESCRIPTION = "Лучшая доска объявлений в городе"
MAX_ADS_PER_USER = 10

# ==================== 3.3.2 Параметры баз данных ====================
# Используем SQLite для простоты и безопасности
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
        'TIME_ZONE': 'UTC',
    },
    'auth_db': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'auth.db',
        'TIME_ZONE': 'UTC',
    }
}

# Роутер для нескольких БД
DATABASE_ROUTERS = ['samplesite.routers.AuthRouter']

# Настройки полей по умолчанию
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ==================== 3.3.3 Список приложений ====================
INSTALLED_APPS = [
    'bboard',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

# ==================== 3.3.4 Список посредников ====================
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ==================== 3.3.5 Языковые настройки ====================
LANGUAGE_CODE = 'ru-ru'
USE_I18N = True
USE_L10N = True
TIME_ZONE = 'Europe/Moscow'
USE_TZ = True

# Форматы для русского языка
DATE_FORMAT = 'd E Y'
DATETIME_FORMAT = 'd E Y H:i'
SHORT_DATE_FORMAT = 'd.m.Y'
SHORT_DATETIME_FORMAT = 'd.m.Y H:i'
TIME_FORMAT = 'H:i'

DATE_INPUT_FORMATS = ['%d.%m.%Y', '%Y-%m-%d']
DATETIME_INPUT_FORMATS = ['%d.%m.%Y %H:%M', '%Y-%m-%d %H:%M']
TIME_INPUT_FORMATS = ['%H:%M', '%H:%M:%S']

DECIMAL_SEPARATOR = ','
THOUSAND_SEPARATOR = ' '
USE_THOUSAND_SEPARATOR = True
NUMBER_GROUPING = 3
FIRST_DAY_OF_WEEK = 1

# ==================== Остальные настройки ====================
WSGI_APPLICATION = 'samplesite.wsgi.application'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Парольная валидация
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 8,
        }
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Статические файлы
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'static'

# Медиа файлы
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Настройки безопасности
if not DEBUG:
    # В продакшене всегда включаем эти настройки
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = 'DENY'
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 31536000  # 1 year
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True

# Настройки сессии
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 1209600  # 2 недели

# Настройки почты (консоль для разработки)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Логирование
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'WARNING',
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': os.getenv('DJANGO_LOG_LEVEL', 'INFO'),
            'propagate': False,
        },
    },
}

# ==================== Кастомные настройки ====================

# Отключаем некоторые фичи в DEBUG режиме для безопасности
if DEBUG:
    # Показываем подробные ошибки только в DEBUG режиме
    import mimetypes
    mimetypes.add_type("application/javascript", ".js", True)
    
    # Увеличиваем лимит данных для отладки
    DATA_UPLOAD_MAX_MEMORY_SIZE = 52428800  # 50 MB
    FILE_UPLOAD_MAX_MEMORY_SIZE = 52428800  # 50 MB
