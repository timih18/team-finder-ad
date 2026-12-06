"""Конфигурация приложения projects."""
from django.apps import AppConfig


class ProjectsConfig(AppConfig):
    """Класс конфигурации приложения projects."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'projects'
    verbose_name = 'Проекты'
