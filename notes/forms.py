from django import forms

from .models import Note

"""
Forms used by the Sticky Notes application.
"""


class NoteForm(forms.ModelForm):
    """
    Model form used to create and edit Note objects.
    """

    class Meta:
        model = Note
        fields = ['title', 'content']
