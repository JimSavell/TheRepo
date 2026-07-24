from .models import Note
from .forms import NoteForm
from django.shortcuts import get_object_or_404, redirect, render

"""
Views for the Sticky Notes application.

These views provide CRUD (Create, Read, Update, Delete)
functionality for managing notes.
"""


def note_list(request):

    """
    Display a list of all notes stored in the database.
    """
    notes = Note.objects.all()

    context = {
        'notes': notes
    }

    return render(request, 'notes/note_list.html', context)


def note_create(request):
    """
    Create a new note.

    Displays an empty form for GET requests and saves
    the submitted note for valid POST requests.
    """
    if request.method == 'POST':
        form = NoteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm()

    context = {
        'form': form
    }

    return render(request, 'notes/note_form.html', context)


def note_update(request, pk):
    """
    Edit an existing note.
    """
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm(instance=note)

    context = {
        "form": form,
        "note": note,
    }

    return render(request, "notes/note_form.html", context)


def note_delete(request, pk):
    """
    Delete an existing note after user confirmation.
    """
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        note.delete()
        return redirect("note_list")

    context = {
        "note": note,
    }

    return render(request, "notes/note_confirm_delete.html", context)


def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk)

    context = {
        "note": note,
    }

    return render(request, "notes/note_detail.html", context)
