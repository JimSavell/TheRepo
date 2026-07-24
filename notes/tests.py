"""Tests for the Sticky Notes application.

The suite covers the Note model, NoteForm, URL routing, and all CRUD views.
"""

from django.test import TestCase
from django.urls import resolve, reverse

from .forms import NoteForm
from .models import Note
from .views import (
    note_create,
    note_delete,
    note_detail,
    note_list,
    note_update,
)


class NoteModelTests(TestCase):
    """Verify the Note model stores and represents note data correctly."""

    def setUp(self):
        """Create a reusable note for each model test."""
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test note.",
        )

    def test_note_stores_title(self):
        """A note should preserve its submitted title."""
        self.assertEqual(self.note.title, "Test Note")

    def test_note_stores_content(self):
        """A note should preserve its submitted content."""
        self.assertEqual(self.note.content, "This is a test note.")

    def test_note_string_representation_is_title(self):
        """Converting a note to text should return its title."""
        self.assertEqual(str(self.note), "Test Note")

    def test_note_timestamps_are_created(self):
        """Creation and modification timestamps should be populated."""
        self.assertIsNotNone(self.note.created_at)
        self.assertIsNotNone(self.note.modified_at)


class NoteFormTests(TestCase):
    """Verify validation behavior for the note ModelForm."""

    def test_form_accepts_valid_data(self):
        """A title and content should produce a valid form."""
        form = NoteForm(
            data={"title": "Valid Note", "content": "Valid content."}
        )
        self.assertTrue(form.is_valid())

    def test_form_rejects_missing_title(self):
        """The required title field should reject an empty value."""
        form = NoteForm(
            data={"title": "", "content": "Content without a title."}
        )
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_form_rejects_missing_content(self):
        """The required content field should reject an empty value."""
        form = NoteForm(
            data={"title": "Title without content", "content": ""}
        )
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)


class NoteURLTests(TestCase):
    """Verify named URL patterns resolve to the intended views."""

    def test_note_list_url_resolves(self):
        self.assertEqual(resolve(reverse("note_list")).func, note_list)

    def test_note_create_url_resolves(self):
        self.assertEqual(resolve(reverse("note_create")).func, note_create)

    def test_note_detail_url_resolves(self):
        self.assertEqual(
            resolve(reverse("note_detail", args=[1])).func,
            note_detail,
        )

    def test_note_update_url_resolves(self):
        self.assertEqual(
            resolve(reverse("note_update", args=[1])).func,
            note_update,
        )

    def test_note_delete_url_resolves(self):
        self.assertEqual(
            resolve(reverse("note_delete", args=[1])).func,
            note_delete,
        )


class NoteViewTests(TestCase):
    """Verify list, detail, create, update, and delete workflows."""

    def setUp(self):
        """Create a reusable note for each view test."""
        self.note = Note.objects.create(
            title="Existing Note",
            content="Original content.",
        )

    def test_note_list_view_displays_notes(self):
        """The list page should load and display saved notes."""
        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_list.html")
        self.assertContains(response, "Existing Note")
        self.assertContains(response, "Original content.")

    def test_note_detail_view_displays_selected_note(self):
        """The detail page should show the requested note."""
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_detail.html")
        self.assertContains(response, "Existing Note")
        self.assertContains(response, "Original content.")

    def test_note_detail_view_returns_404_for_unknown_note(self):
        """An invalid note identifier should produce a 404 response."""
        response = self.client.get(reverse("note_detail", args=[9999]))
        self.assertEqual(response.status_code, 404)

    def test_note_create_get_displays_blank_form(self):
        """A GET request should display the creation form."""
        response = self.client.get(reverse("note_create"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")
        self.assertIsInstance(response.context["form"], NoteForm)

    def test_note_create_post_saves_note(self):
        """A valid POST request should create a note and redirect."""
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "Created Note",
                "content": "Created through the form.",
            },
        )

        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(
            Note.objects.filter(title="Created Note").exists()
        )

    def test_note_create_invalid_post_does_not_save(self):
        """Invalid submitted data should not save a note."""
        count_before = Note.objects.count()

        response = self.client.post(
            reverse("note_create"),
            {"title": "", "content": "Missing title."},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), count_before)
        self.assertIn("title", response.context["form"].errors)

    def test_note_update_get_populates_form(self):
        """A GET request should display existing note values."""
        response = self.client.get(
            reverse("note_update", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")
        self.assertEqual(response.context["form"].instance, self.note)
        self.assertContains(response, "Existing Note")

    def test_note_update_post_changes_note(self):
        """A valid POST request should update the selected note."""
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {"title": "Updated Note", "content": "Updated content."},
        )

        self.assertRedirects(response, reverse("note_list"))
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Note")
        self.assertEqual(self.note.content, "Updated content.")

    def test_note_delete_get_displays_confirmation(self):
        """A GET request should display the deletion confirmation."""
        response = self.client.get(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "notes/note_confirm_delete.html",
        )
        self.assertContains(response, "Existing Note")

    def test_note_delete_post_removes_note(self):
        """A confirmed POST request should delete the selected note."""
        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(
            Note.objects.filter(pk=self.note.pk).exists()
        )

    def test_update_returns_404_for_unknown_note(self):
        """Editing an invalid identifier should return 404."""
        response = self.client.get(reverse("note_update", args=[9999]))
        self.assertEqual(response.status_code, 404)

    def test_delete_returns_404_for_unknown_note(self):
        """Deleting an invalid identifier should return 404."""
        response = self.client.get(reverse("note_delete", args=[9999]))
        self.assertEqual(response.status_code, 404)
