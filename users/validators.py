"""Валидаторы для форм."""
import re
from urllib.parse import urlsplit

from django.core.exceptions import ValidationError


def normalize_phone(phone):
    """Проверка корректности номера телефона."""
    digits = re.sub(r'\D', '', phone)

    if len(digits) != 11 or digits[0] not in ('7', '8'):
        raise ValidationError('Введите корректный номер телефона')

    return '+7' + digits[1:]


def validate_github_url(value):
    """Проверка корректности ссылки на Github."""
    parsed_url = urlsplit(value)

    if parsed_url.netloc not in ('github.com', 'www.github.com'):
        raise ValidationError('URL должен быть ссылкой на github.com')
