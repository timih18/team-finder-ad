"""Модуль для работы с аватарками пользователей."""
import io
import random

from PIL import Image, ImageDraw, ImageFont

COLORS = [
    (255, 182, 193),  # Light Pink
    (173, 216, 230),  # Light Blue
    (240, 230, 140),  # Khaki
    (221, 160, 221),  # Plum
    (152, 251, 152),  # Pale Green
    (255, 218, 185),  # Peach Puff
    (176, 224, 230),  # Powder Blue
]
FONT = 'static/fonts/Neue_Haas_Grotesk_Display_Pro_75_Bold.otf'


def generate_avatar(letter):
    """Метод генерации аватарки."""
    image = Image.new('RGB', size=(200, 200), color=random.choice(COLORS))
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(FONT, 100)

    bbox = draw.textbbox((0, 0), letter, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = (200 - text_width) / 2
    y = (200 - text_height) / 2 - bbox[1]
    draw.text((x, y), letter, font=font, fill=(255, 255, 255))

    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)

    return buffer
