"""Root pytest configuration — forces SQLite for the test run regardless of .env."""
import os

os.environ.setdefault("USE_SQLITE", "True")
os.environ.setdefault("SECRET_KEY", "test-secret-key")
os.environ.setdefault("DEBUG", "True")
os.environ.setdefault("EMAIL_BACKEND", "django.core.mail.backends.locmem.EmailBackend")
