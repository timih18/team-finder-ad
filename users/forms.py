"""Формы для приложения users."""
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserChangeForm

from .validators import normalize_phone, validate_github_url

User = get_user_model()


class UserCreationForm(forms.ModelForm):
    """Форма создания пользователя."""

    class Meta:
        """Метакласс."""

        model = User
        fields = ('email', 'name', 'surname', 'password')
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }

    def save(self, commit=True):
        """Сохранение пользователя."""
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class UserChangeForm(UserChangeForm):
    """Форма измененияьпользователя."""

    github_url = forms.URLField(validators=[validate_github_url])

    class Meta(UserChangeForm.Meta):
        """Метакласс."""

        model = User
        fields = (
            'name', 'surname', 'avatar',
            'phone', 'github_url', 'about'
        )

    def clean_phone(self):
        """Приведение номера телефона к единому формату."""
        phone = self.cleaned_data.get('phone')
        return normalize_phone(phone)
