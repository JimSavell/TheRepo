"""Application configuration for the notes Django app."""

from django.apps import AppConfig


class NotesConfig(AppConfig):
    """Configure application-level settings for the notes app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "notes"
