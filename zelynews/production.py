"""Production settings for the public WSGI and ASGI entry points."""

import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

from .settings import *  # noqa: F403

DEBUG = False

SECRET_KEY = os.environ.get("ZELY_SECRET_KEY", "").strip()
ALLOWED_HOSTS = [
    host.strip() for host in os.environ.get("ZELY_ALLOWED_HOSTS", "").split(",") if host.strip()
]

if len(SECRET_KEY) < 50 or len(set(SECRET_KEY)) < 5 or SECRET_KEY.startswith("django-insecure-"):
    raise ImproperlyConfigured("Set ZELY_SECRET_KEY to a strong, randomly generated key.")
if not ALLOWED_HOSTS or "*" in ALLOWED_HOSTS:
    raise ImproperlyConfigured("Set ZELY_ALLOWED_HOSTS to the production domain names.")

database_path = os.environ.get("ZELY_DB_PATH", "").strip()
if not database_path or not Path(database_path).is_absolute():
    raise ImproperlyConfigured("Set ZELY_DB_PATH to an absolute database path.")
DATABASES = {"default": {**DATABASES["default"], "NAME": Path(database_path)}}  # noqa: F405

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31_536_000
