FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1         PYTHONUNBUFFERED=1         PIP_NO_CACHE_DIR=off         PIP_DISABLE_PIP_VERSION_CHECK=on         PIP_DEFAULT_TIMEOUT=100         POETRY_VIRTUALENVS_CREATE=false

# System deps
RUN apt-get update && apt-get install -y --no-install-recommends         build-essential         libpq-dev         && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python deps first (cache layer)
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r /app/requirements.txt

# Copy project
COPY . /app

# Static
ENV DJANGO_SETTINGS_MODULE=online_school.settings
RUN python manage.py collectstatic --noinput || true

EXPOSE 8000

# Entrypoint runs migrate then starts gunicorn
CMD ["bash", "-lc", "python manage.py migrate --noinput && gunicorn online_school.wsgi:application --bind 0.0.0.0:${PORT:-8000}"]
