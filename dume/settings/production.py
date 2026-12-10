"""
Legacy production settings (Fly.io). Site now ships as static GitHub Pages.
Kept for local reference; prefer dume.settings.static_build for publishes.
"""

from .base import *
import os

SECRET_KEY = os.environ.get("SECRET_KEY", "django-insecure-test-key-change-in-production")
DEBUG = os.environ.get("DEBUG", "False") == "True"
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "ddumes.com,www.ddumes.com").split(",")
