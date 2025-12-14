"""
Кастомные валидаторы для моделей.
Раздел 4.7: Валидация модели. Валидаторы
"""

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
import re

class ForbiddenWordsValidator:
    """
    Валидатор для проверки на запрещенные слова.
    Раздел 4.7.3: Написание своих валидаторов
    """
    
    def __init__(self, forbidden_words=None):
        self.forbidden_words = forbidden_words or [
            'спам', 'мошенничество', 'обман', 'халява'
        ]
    
    def __call__(self, value):
        """
        Проверяет значение на наличие запрещенных слов.
        """
        if not isinstance(value, str):
            return
            
        value_lower = value.lower()
        for word in self.forbidden_words:
            if word in value_lower:
                raise ValidationError(
                    _('Текст содержит запрещенное слово: %(word)s'),
                    code='forbidden_word',
                    params={'word': word}
                )

class PriceValidator:
    """
    Валидатор для проверки цены.
    Раздел 4.7.3: Написание своих валидаторов
    """
    
    def __call__(self, value):
        if value <= 0:
            raise ValidationError(
                _('Цена должна быть положительным числом'),
                code='invalid_price'
            )
        
        # Максимальная цена 1 миллиард
        if value > 1000000000:
            raise ValidationError(
                _('Цена не может превышать 1 000 000 000'),
                code='price_too_high'
            )

class PhoneValidator:
    """
    Валидатор для проверки номера телефона.
    Раздел 4.7.3: Написание своих валидаторов
    """
    
    def __call__(self, value):
        pattern = r'^\+7 \(\d{3}\) \d{3}-\d{2}-\d{2}$'
        if not re.match(pattern, value):
            raise ValidationError(
                _('Введите телефон в формате: +7 (XXX) XXX-XX-XX'),
                code='invalid_phone'
            )

class EmailDomainValidator:
    """
    Валидатор для проверки домена email.
    Раздел 4.7.3: Написание своих валидаторов
    """
    
    def __init__(self, allowed_domains=None):
        self.allowed_domains = allowed_domains or [
            'gmail.com', 'yandex.ru', 'mail.ru'
        ]
    
    def __call__(self, value):
        if '@' not in value:
            return
            
        domain = value.split('@')[1]
        if domain not in self.allowed_domains:
            raise ValidationError(
                _('Домен %(domain)s не разрешен. Разрешены: %(allowed)s'),
                code='invalid_domain',
                params={'domain': domain, 'allowed': ', '.join(self.allowed_domains)}
            )
