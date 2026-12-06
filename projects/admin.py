"""Административный интерфейс приложения projects."""
from django.contrib import admin

from .models import Project

# Register your models here.
admin.site.register(Project)
