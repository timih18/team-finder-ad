#!/bin/bash
set -e

while ! python -c "import socket; s=socket.socket(); s.settimeout(2); s.connect(('${POSTGRES_HOST:-db}', ${POSTGRES_PORT:-5432})); s.close()" 2>/dev/null; do
    echo "Ожидание базы данных ${POSTGRES_HOST:-db}:${POSTGRES_PORT:-5432}..."
    sleep 1
done

echo "Применение миграций"
python manage.py migrate --noinput

echo "Сборка статики"
python manage.py collectstatic --noinput

echo "Запуск gunicorn"
exec "$@"