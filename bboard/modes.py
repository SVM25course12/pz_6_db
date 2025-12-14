from django.db import models
from django.urls import reverse
from django.core.validators import (
    MinLengthValidator, MaxLengthValidator, MinValueValidator, 
    MaxValueValidator, RegexValidator, EmailValidator, URLValidator
)
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
import uuid

# Импортируем наши кастомные валидаторы
from .validators import (
    ForbiddenWordsValidator, PriceValidator, 
    PhoneValidator, EmailDomainValidator
)

# ==================== 4.2.2: Классы полей моделей ====================

class Bb(models.Model):
    """
    Основная модель объявления.
    Демонстрирует различные типы полей и их параметры.
    """
    
    # ==================== 4.2.3: Поле со списком ====================
    class AdType(models.TextChoices):
        """Перечисление для поля со списком"""
        SELL = 'sell', _('Продам')
        BUY = 'buy', _('Куплю')
        EXCHANGE = 'exchange', _('Обменяю')
        RENT = 'rent', _('Сдам в аренду')
        SERVICE = 'service', _('Услуга')
        
        # 4.2.3: Пустой пункт в списке
        __empty__ = _('Выберите тип объявления')
    
    # ==================== 4.2.1: Параметры полей ====================
    
    # Строковые поля
    title = models.CharField(
        max_length=200,
        verbose_name=_('Заголовок'),
        help_text=_('Краткое описание товара/услуги'),
        validators=[
            MinLengthValidator(10, _('Заголовок должен содержать минимум 10 символов')),
            MaxLengthValidator(200),
            ForbiddenWordsValidator(),  # 4.7.3: Наш кастомный валидатор
        ],
        error_messages={
            'required': _('Пожалуйста, укажите заголовок'),
            'max_length': _('Заголовок слишком длинный'),
        }
    )
    
    # Поле со списком (4.2.3)
    ad_type = models.CharField(
        max_length=20,
        choices=AdType.choices,
        default=AdType.SELL,
        verbose_name=_('Тип объявления'),
        db_index=True,  # 4.2.1: Создаем индекс
    )
    
    # Текстовое поле
    content = models.TextField(
        verbose_name=_('Описание'),
        help_text=_('Подробное описание товара/услуги'),
        validators=[ForbiddenWordsValidator()],
        blank=True,  # 4.2.1: Необязательное поле
        default='',  # 4.2.1: Значение по умолчанию
    )
    
    # Числовые поля
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_('Цена'),
        validators=[
            PriceValidator(),  # 4.7.3: Наш кастомный валидатор
            MinValueValidator(0),
            MaxValueValidator(1000000000),
        ],
        db_index=True,
    )
    
    # Поле с фиксированными десятичными знаками
    discount = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name=_('Скидка (%)'),
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    
    # Целочисленные поля разных типов
    views_count = models.PositiveIntegerField(
        verbose_name=_('Количество просмотров'),
        default=0,
        editable=False,  # 4.2.1: Не редактируется в формах
    )
    
    quantity = models.PositiveSmallIntegerField(
        verbose_name=_('Количество'),
        default=1,
        validators=[MinValueValidator(1)],
    )
    
    # Логическое поле
    is_active = models.BooleanField(
        verbose_name=_('Активно'),
        default=True,
        db_index=True,
    )
    
    # NullBooleanField больше нет, используем BooleanField с null=True
    is_verified = models.BooleanField(
        verbose_name=_('Проверено'),
        null=True,  # Может быть True, False или NULL
        blank=True,
    )
    
    # UUID поле
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        verbose_name=_('UUID'),
    )
    
    # JSON поле (с Django 3.1)
    metadata = models.JSONField(
        verbose_name=_('Метаданные'),
        default=dict,
        blank=True,
        help_text=_('Дополнительные данные в формате JSON'),
    )
    
    # Email поле
    contact_email = models.EmailField(
        verbose_name=_('Email для связи'),
        blank=True,
        validators=[EmailDomainValidator()],  # 4.7.3: Наш валидатор
    )
    
    # URL поле
    external_link = models.URLField(
        verbose_name=_('Внешняя ссылка'),
        blank=True,
        validators=[URLValidator()],
    )
    
    # IP поле
    ip_address = models.GenericIPAddressField(
        verbose_name=_('IP-адрес'),
        protocol='IPv4',
        blank=True,
        null=True,
        editable=False,
    )
    
    # Поле с регулярным выражением
    phone = models.CharField(
        max_length=20,
        verbose_name=_('Телефон'),
        blank=True,
        validators=[
            PhoneValidator(),  # 4.7.3: Наш кастомный валидатор
            RegexValidator(
                regex=r'^\+?[1-9]\d{1,14}$',
                message=_('Введите корректный номер телефона'),
                code='invalid_phone'
            )
        ],
    )
    
    # Дата и время
    created_at = models.DateTimeField(
        verbose_name=_('Дата создания'),
        auto_now_add=True,  # 4.2.2: Автоматически при создании
        db_index=True,
    )
    
    updated_at = models.DateTimeField(
        verbose_name=_('Дата обновления'),
        auto_now=True,  # 4.2.2: Автоматически при сохранении
    )
    
    published = models.DateTimeField(
        verbose_name=_('Дата публикации'),
        auto_now_add=True,
        db_index=True,
    )
    
    # Длительность
    duration_days = models.DurationField(
        verbose_name=_('Длительность публикации'),
        blank=True,
        null=True,
    )
    
    # ==================== 4.3.1: Связь один-ко-многим ====================
    rubric = models.ForeignKey(
        'Rubric',
        on_delete=models.PROTECT,
        verbose_name=_('Рубрика'),
        related_name='ads',  # Обратная связь
        null=True,
        blank=True,
    )
    
    # ==================== 4.3.3: Связь многие-ко-многим ====================
    tags = models.ManyToManyField(
        'Tag',
        verbose_name=_('Теги'),
        blank=True,
        related_name='ads',
    )
    
    # ==================== 4.2.1: Другие параметры ====================
    slug = models.SlugField(
        verbose_name=_('Slug'),
        max_length=250,
        unique_for_date='published',  # Уникален в пределах даты
        blank=True,
        allow_unicode=True,  # Разрешаем Unicode символы
    )
    
    # Бинарное поле (для демонстрации)
    # binary_data = models.BinaryField(
    #     verbose_name=_('Бинарные данные'),
    #     blank=True,
    #     null=True,
    # )
    
    class Meta:
        """
        4.4: Параметры модели
        """
        verbose_name = _('Объявление')
        verbose_name_plural = _('Объявления')
        ordering = ['-published']  # Сортировка по умолчанию
        indexes = [
            models.Index(fields=['title', 'rubric']),
            models.Index(fields=['price'], name='price_idx'),
            models.Index(fields=['created_at', 'is_active']),
        ]
        constraints = [
            models.CheckConstraint(
                check=models.Q(price__gte=0),
                name='price_positive'
            ),
            models.UniqueConstraint(
                fields=['title', 'rubric'],
                name='unique_ad_per_rubric'
            ),
        ]
        permissions = [
            ('can_verify', 'Может проверять объявления'),
            ('can_feature', 'Может выделять объявления'),
        ]
        default_permissions = ('add', 'change', 'delete', 'view')
        get_latest_by = 'published'
        
    # ==================== 4.5: Интернет-адрес модели ====================
    def get_absolute_url(self):
        """
        Возвращает абсолютный URL для модели.
        """
        return reverse('bboard:ad_detail', kwargs={'pk': self.pk})
    
    # ==================== 4.6: Методы модели ====================
    def __str__(self):
        """Строковое представление"""
        return f"{self.title} - {self.price} руб."
    
    def clean(self):
        """
        4.7.4: Валидация модели (уровень модели)
        Проверяет согласованность данных.
        """
        super().clean()
        
        # Проверка: если цена больше 100000, требуется контактный телефон
        if self.price > 100000 and not self.phone:
            raise ValidationError({
                'phone': _('Для товаров дороже 100 000 руб. требуется указать телефон')
            })
        
        # Проверка: скидка не может быть больше цены
        if self.discount > 100:
            raise ValidationError({
                'discount': _('Скидка не может превышать 100%')
            })
    
    # Кастомные методы
    def calculate_discount_price(self):
        """Рассчитывает цену со скидкой"""
        from decimal import Decimal
        discount_decimal = Decimal(self.discount) / Decimal(100)
        return self.price * (Decimal(1) - discount_decimal)
    
    def increment_views(self):
        """Увеличивает счетчик просмотров"""
        self.views_count += 1
        self.save(update_fields=['views_count'])
    
    def is_new(self):
        """Проверяет, новое ли объявление (меньше 3 дней)"""
        from django.utils.timezone import now
        from datetime import timedelta
        return now() - self.created_at < timedelta(days=3)
    
    def get_short_description(self):
        """Возвращает короткое описание"""
        if len(self.content) > 100:
            return self.content[:100] + '...'
        return self.content
    
    # 4.4.1: Доступ к параметрам модели из кода
    @classmethod
    def get_model_info(cls):
        """Возвращает информацию о модели"""
        return {
            'name': cls._meta.verbose_name,
            'plural_name': cls._meta.verbose_name_plural,
            'fields': [f.name for f in cls._meta.fields],
            'ordering': cls._meta.ordering,
        }
    
    # Менеджер для кастомных запросов
    objects = models.Manager()
    
    # Метод для демонстрации вызова из кода
    def save(self, *args, **kwargs):
        """Переопределенный метод сохранения"""
        # Автоматически генерируем slug из заголовка
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.title)[:250]
        
        # Валидация перед сохранением
        self.full_clean()
        super().save(*args, **kwargs)

# ==================== 4.3.1: Рубрики с иерархией ====================
class Rubric(models.Model):
    """Рубрика объявлений с возможностью вложенности"""
    
    name = models.CharField(
        max_length=100,
        verbose_name=_('Название'),
        db_index=True,
    )
    
    # Самоссылающаяся связь для иерархии
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        verbose_name=_('Родительская рубрика'),
        null=True,
        blank=True,
        related_name='children',
    )
    
    # Поле со списком для типа рубрики
    class RubricType(models.IntegerChoices):
        MAIN = 1, _('Основная')
        SECONDARY = 2, _('Вторичная')
        ARCHIVE = 3, _('Архивная')
    
    rubric_type = models.IntegerField(
        choices=RubricType.choices,
        default=RubricType.MAIN,
        verbose_name=_('Тип рубрики'),
    )
    
    slug = models.SlugField(
        verbose_name=_('Slug'),
        max_length=100,
        unique=True,
    )
    
    description = models.TextField(
        verbose_name=_('Описание'),
        blank=True,
    )
    
    is_active = models.BooleanField(
        verbose_name=_('Активна'),
        default=True,
        db_index=True,
    )
    
    order = models.PositiveIntegerField(
        verbose_name=_('Порядок'),
        default=0,
        db_index=True,
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Дата создания'),
    )
    
    class Meta:
        verbose_name = _('Рубрика')
        verbose_name_plural = _('Рубрики')
        ordering = ['order', 'name']
        indexes = [
            models.Index(fields=['parent', 'is_active']),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=['name', 'parent'],
                name='unique_rubric_name'
            ),
        ]
    
    def __str__(self):
        if self.parent:
            return f"{self.parent} → {self.name}"
        return self.name
    
    def get_absolute_url(self):
        return reverse('bboard:rubric_detail', kwargs={'slug': self.slug})
    
    def get_full_path(self):
        """Возвращает полный путь рубрики"""
        path = []
        current = self
        while current:
            path.insert(0, current.name)
            current = current.parent
        return ' → '.join(path)
    
    def get_ads_count(self):
        """Возвращает количество объявлений в рубрике"""
        return self.ads.count()

# ==================== 4.3.3: Модель для связи многие-ко-многим ====================
class Tag(models.Model):
    """Теги для объявлений"""
    
    name = models.CharField(
        max_length=50,
        verbose_name=_('Название'),
        unique=True,
        db_index=True,
    )
    
    slug = models.SlugField(
        verbose_name=_('Slug'),
        max_length=50,
        unique=True,
    )
    
    color = models.CharField(
        max_length=7,
        verbose_name=_('Цвет'),
        default='#007bff',
        help_text=_('Цвет в формате HEX, например #007bff'),
    )
    
    description = models.TextField(
        verbose_name=_('Описание'),
        blank=True,
    )
    
    is_popular = models.BooleanField(
        verbose_name=_('Популярный'),
        default=False,
        db_index=True,
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Дата создания'),
    )
    
    class Meta:
        verbose_name = _('Тег')
        verbose_name_plural = _('Теги')
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('bboard:tag_detail', kwargs={'slug': self.slug})
    
    def get_ads_count(self):
        return self.ads.count()

# ==================== 4.3.2: Связь один-к-одному ====================
class UserProfile(models.Model):
    """
    Профиль пользователя.
    Связь один-к-одному с моделью User.
    """
    
    from django.contrib.auth.models import User
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        verbose_name=_('Пользователь'),
        related_name='profile',
        primary_key=True,  # Используем user как первичный ключ
    )
    
    avatar = models.ImageField(
        verbose_name=_('Аватар'),
        upload_to='avatars/%Y/%m/%d/',
        blank=True,
        null=True,
    )
    
    phone = models.CharField(
        max_length=20,
        verbose_name=_('Телефон'),
        blank=True,
        validators=[PhoneValidator()],
    )
    
    address = models.TextField(
        verbose_name=_('Адрес'),
        blank=True,
    )
    
    birth_date = models.DateField(
        verbose_name=_('Дата рождения'),
        null=True,
        blank=True,
    )
    
    # Поле со списком для статуса
    class Status(models.TextChoices):
        BEGINNER = 'beginner', _('Новичок')
        ACTIVE = 'active', _('Активный')
        TRUSTED = 'trusted', _('Проверенный')
        VIP = 'vip', _('VIP')
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.BEGINNER,
        verbose_name=_('Статус'),
        db_index=True,
    )
    
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        verbose_name=_('Рейтинг'),
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
    )
    
    about = models.TextField(
        verbose_name=_('О себе'),
        blank=True,
    )
    
    website = models.URLField(
        verbose_name=_('Веб-сайт'),
        blank=True,
    )
    
    # JSON поле для дополнительных данных
    social_links = models.JSONField(
        verbose_name=_('Социальные сети'),
        default=dict,
        blank=True,
    )
    
    email_notifications = models.BooleanField(
        verbose_name=_('Email уведомления'),
        default=True,
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Дата регистрации'),
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_('Дата обновления'),
    )
    
    class Meta:
        verbose_name = _('Профиль пользователя')
        verbose_name_plural = _('Профили пользователей')
        ordering = ['-rating', 'user__username']
    
    def __str__(self):
        return f"Профиль: {self.user.username}"
    
    def get_absolute_url(self):
        return reverse('bboard:profile', kwargs={'username': self.user.username})
    
    def get_ads_count(self):
        """Количество объявлений пользователя"""
        return Bb.objects.filter(contact_email=self.user.email).count()
    
    def get_age(self):
        """Возвращает возраст пользователя"""
        from datetime import date
        if self.birth_date:
            today = date.today()
            return today.year - self.birth_date.year - (
                (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
            )
        return None

# ==================== 4.8: Модель для демонстрации инспекции БД ====================
class LegacyAd(models.Model):
    """
    Модель, созданная на основе существующей таблицы БД.
    Раздел 4.8: Создание моделей на основе существующих баз данных
    """
    
    # Указываем имя существующей таблицы
    class Meta:
        managed = False  # Не управляется миграциями Django
        db_table = 'legacy_ads'  # Имя существующей таблицы
    
    # Поля должны соответствовать столбцам в существующей таблице
    id = models.IntegerField(primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created = models.DateTimeField()
    
    def __str__(self):
        return self.title

# ==================== Дополнительная модель для демонстрации ====================
class AdImage(models.Model):
    """
    Изображения для объявлений.
    Демонстрирует связь ForeignKey и работу с файлами.
    """
    
    ad = models.ForeignKey(
        Bb,
        on_delete=models.CASCADE,
        verbose_name=_('Объявление'),
        related_name='images',
    )
    
    image = models.ImageField(
        verbose_name=_('Изображение'),
        upload_to='ads/%Y/%m/%d/',
    )
    
    caption = models.CharField(
        max_length=200,
        verbose_name=_('Подпись'),
        blank=True,
    )
    
    is_main = models.BooleanField(
        verbose_name=_('Главное изображение'),
        default=False,
        db_index=True,
    )
    
    order = models.PositiveIntegerField(
        verbose_name=_('Порядок'),
        default=0,
        db_index=True,
    )
    
    uploaded_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Дата загрузки'),
    )
    
    class Meta:
        verbose_name = _('Изображение объявления')
        verbose_name_plural = _('Изображения объявлений')
        ordering = ['order', 'uploaded_at']
        indexes = [
            models.Index(fields=['ad', 'is_main']),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=['ad', 'order'],
                name='unique_image_order'
            ),
        ]
    
    def __str__(self):
        return f"Изображение для {self.ad.title}"
    
    def save(self, *args, **kwargs):
        # Если это главное изображение, снимаем флаг с других изображений этого объявления
        if self.is_main:
            AdImage.objects.filter(ad=self.ad, is_main=True).update(is_main=False)
        super().save(*args, **kwargs)

# ==================== Модель для демонстрации сложных связей ====================
class AdView(models.Model):
    """
    Статистика просмотров объявлений.
    Демонстрирует связь с пользователем и объявлением.
    """
    
    ad = models.ForeignKey(
        Bb,
        on_delete=models.CASCADE,
        verbose_name=_('Объявление'),
        related_name='views_log',
    )
    
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        verbose_name=_('Пользователь'),
        null=True,
        blank=True,
        related_name='ad_views',
    )
    
    ip_address = models.GenericIPAddressField(
        verbose_name=_('IP-адрес'),
    )
    
    user_agent = models.TextField(
        verbose_name=_('User Agent'),
        blank=True,
    )
    
    viewed_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Время просмотра'),
        db_index=True,
    )
    
    session_key = models.CharField(
        max_length=40,
        verbose_name=_('Ключ сессии'),
        blank=True,
        db_index=True,
    )
    
    class Meta:
        verbose_name = _('Просмотр объявления')
        verbose_name_plural = _('Просмотры объявлений')
        ordering = ['-viewed_at']
        indexes = [
            models.Index(fields=['ad', 'viewed_at']),
            models.Index(fields=['user', 'viewed_at']),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=['ad', 'session_key', 'viewed_at__date'],
                name='unique_view_per_session_per_day'
            ),
        ]
    
    def __str__(self):
        return f"Просмотр {self.ad.title} в {self.viewed_at}"

