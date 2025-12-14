"""
Кастомная команда для инициализации баз данных.
Раздел 3.6.2.2: Указание базы данных в административных командах
"""

from django.core.management.base import BaseCommand
from django.core.management import call_command

class Command(BaseCommand):
    help = 'Инициализирует все базы данных проекта'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--skip-auth',
            action='store_true',
            help='Пропустить создание суперпользователя',
        )
    
    def handle(self, *args, **options):
        self.stdout.write('Инициализация баз данных...')
        
        # Применяем миграции к основной базе
        self.stdout.write('1. Применяем миграции к основной базе (default)...')
        call_command('migrate', database='default', interactive=False)
        
        # Применяем миграции к базе аутентификации
        self.stdout.write('2. Применяем миграции к базе аутентификации (auth_db)...')
        call_command('migrate', database='auth_db', interactive=False)
        
        if not options['skip_auth']:
            # Создаем суперпользователя в базе аутентификации
            self.stdout.write('3. Создаем суперпользователя...')
            call_command('createsuperuser', database='auth_db')
        
        self.stdout.write(self.style.SUCCESS('Базы данных успешно инициализированы!'))
