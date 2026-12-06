"""Модели приложения projects."""
from django.contrib.auth import get_user_model
from django.db import models

STATUSES = [("open", "Открыт"), ("closed", "Закрыт")]
User = get_user_model()


class Project(models.Model):
    """Модель проекта."""

    name = models.CharField('Название', max_length=200)
    description = models.TextField('Описание', blank=True, null=True)
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE,
        verbose_name='Автор', related_name='owned_projects'
    )
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    github_url = models.URLField('Ссылка на Github', blank=True, null=True)
    status = models.CharField('Статус', choices=STATUSES, default="open")
    participants = models.ManyToManyField(
        User, related_name='participated_projects',
        verbose_name='Участники', blank=True
    )

    class Meta:
        """Метакласс."""

        verbose_name = 'проект'
        verbose_name_plural = 'Проекты'

    def __str__(self):
        """Переопределение метода __str__."""
        return self.name
