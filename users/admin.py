"""Административный интерфейс приложения users."""
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from .forms import UserChangeForm, UserCreationForm

User = get_user_model()


# Register your models here.
class UserAdmin(UserAdmin):
    """Кастомный UserAdmin под свою модель пользователя."""

    add_form = UserCreationForm
    form = UserChangeForm
    model = User
    list_display = [
        'email', 'name', 'surname', 'avatar',
        'phone', 'github_url', 'about',
        'is_active', 'is_staff'
    ]
    list_filter = ('is_staff', 'is_active')
    search_fields = ('email', 'name', 'surname')
    ordering = ('email',)

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Личная информация', {
            'fields': (
                'name', 'surname', 'avatar',
                'phone', 'github_url', 'about'
            )
        }),
        ('Проекты', {
            'fields': ('favorites',)
        }),
        ('Права доступа', {
            'fields': (
                'is_active', 'is_staff',
                'is_superuser', 'groups', 'user_permissions'
            ),
        }),
        ('Важные даты', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'email', 'name', 'surname',
                'password',
                'is_staff', 'is_active'
            ),
        }),
    )


admin.site.register(User, UserAdmin)
