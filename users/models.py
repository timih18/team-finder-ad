"""Модели приложения users."""
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.core.files.base import ContentFile
from django.db import models

from .avatar import generate_avatar


# Create your models here.
class MyUserManager(BaseUserManager):
    """Кастомный UserManager для своей модели пользователя."""

    def create_user(self, email, password=None, **extra_fields):
        """Метод создания пользователя."""
        if not email:
            raise ValueError('Email обязателен')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """Метод создания суперпользователя."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Суперпользователь должен иметь is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(
                'Суперпользователь должен иметь is_superuser=True.'
            )

        return self.create_user(email, password, **extra_fields)


class MyUser(AbstractUser):
    """Кастомная модель пользователя."""

    username = None
    email = models.EmailField('Почта', blank=False, unique=True)
    name = models.CharField('Имя', max_length=124)
    surname = models.CharField('Фамилия', max_length=124)
    avatar = models.ImageField('Аватар', upload_to='avatars/')
    phone = models.CharField(
        'Телефон', max_length=12, unique=True, blank=True, null=True
    )
    github_url = models.URLField('Ссылка на Github', blank=True, null=True)
    about = models.TextField('Описание', max_length=200, blank=True, null=True)
    favorites = models.ManyToManyField(
        'projects.Project', related_name='interested_users',
        verbose_name='Избранные проекты', blank=True
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'surname']
    objects = MyUserManager()

    class Meta:
        """Метакласс."""

        verbose_name = 'пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        """Переопределение метода __str__."""
        return self.name + ' ' + self.surname

    def save(self, *args, **kwargs):
        """Генерация аватарки при создании пользователя."""
        if not self.avatar:
            image = generate_avatar(self.name[0].upper())
            filename = f"{self.email[:self.email.find('@')]}_avatar.png"
            self.avatar.save(
                filename, ContentFile(image.getvalue()), save=False
            )

        super().save(*args, **kwargs)
