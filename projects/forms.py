"""Формы для приложения projects."""
from django import forms

from users.validators import validate_github_url

from .models import Project


class ProjectForm(forms.ModelForm):
    """Форма для доюавления/изменения проекта."""

    github_url = forms.URLField(validators=[validate_github_url])

    class Meta:
        """Метакласс."""

        model = Project
        fields = (
            'name', 'description',
            'github_url', 'status'
        )
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'})
        }
