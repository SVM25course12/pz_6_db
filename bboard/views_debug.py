"""
Вьюшки для демонстрации отладки.
Раздел 3.5: Средства отладки
"""

from django.shortcuts import render
from django.http import HttpResponse
import logging

logger = logging.getLogger(__name__)

def debug_page(request):
    """
    Страница для демонстрации различных ошибок.
    """
    error_type = request.GET.get('error', 'division')
    
    if error_type == 'division':
        # Деление на ноль
        result = 1 / 0
    elif error_type == 'import':
        # Импорт несуществующего модуля
        import nonexistent_module
    elif error_type == 'attribute':
        # Ошибка атрибута
        obj = None
        obj.nonexistent_method()
    elif error_type == 'key':
        # Ошибка ключа словаря
        d = {}
        value = d['nonexistent_key']
    elif error_type == 'index':
        # Ошибка индекса
        lst = []
        value = lst[10]
    elif error_type == 'type':
        # Ошибка типа
        'string' + 123
    elif error_type == 'value':
        # Ошибка значения
        int('not_a_number')
    elif error_type == 'template':
        # Ошибка в шаблоне
        return render(request, 'debug/template_error.html')
    else:
        # Нет ошибки
        return HttpResponse("""
            <h1>Демонстрация отладки</h1>
            <p>Выберите тип ошибки для демонстрации:</p>
            <ul>
                <li><a href="?error=division">Деление на ноль</a></li>
                <li><a href="?error=import">Ошибка импорта</a></li>
                <li><a href="?error=attribute">Ошибка атрибута</a></li>
                <li><a href="?error=key">Ошибка ключа</a></li>
                <li><a href="?error=index">Ошибка индекса</a></li>
                <li><a href="?error=type">Ошибка типа</a></li>
                <li><a href="?error=value">Ошибка значения</a></li>
                <li><a href="?error=template">Ошибка в шаблоне</a></li>
            </ul>
            <p><a href="/admin/">Админка</a></p>
        """)
    
    return HttpResponse(f"Ошибка: {error_type}")

def log_test(request):
    """
    Тестирование системы логирования.
    """
    logger.debug('Это сообщение уровня DEBUG')
    logger.info('Это сообщение уровня INFO')
    logger.warning('Это сообщение уровня WARNING')
    logger.error('Это сообщение уровня ERROR')
    logger.critical('Это сообщение уровня CRITICAL')
    
    # Логирование с дополнительным контекстом
    logger.info('Пользователь посетил страницу логирования', extra={
        'user': request.user.username if request.user.is_authenticated else 'anonymous',
        'ip': request.META.get('REMOTE_ADDR'),
        'path': request.path,
    })
    
    return HttpResponse("""
        <h1>Тестирование логирования</h1>
        <p>В консоль или файл лога должны были быть записаны сообщения разных уровней.</p>
        <p><a href="/bboard/debug/">Вернуться к отладке</a></p>
    """)
