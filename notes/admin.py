"""Django administration configuration for the notes app."""

from django.contrib import admin

from .models import Note


# Register Note so saved notes can be inspected through Django admin.
admin.site.register(Note)
