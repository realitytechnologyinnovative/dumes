"""
Settings used only when baking the site to static HTML for GitHub Pages.
"""

from .base import *

SECRET_KEY = "static-build-only-not-used-at-runtime"
DEBUG = False
ALLOWED_HOSTS = ["*"]

SITE_URL = "https://ddumes.com"

# Drop PWA (django-pwa is incompatible with Django 4.x)
INSTALLED_APPS = [app for app in INSTALLED_APPS if app != "pwa"]

STATIC_ROOT = BASE_DIR / "public" / "static"
STATICFILES_STORAGE = "django.contrib.staticfiles.storage.StaticFilesStorage"
