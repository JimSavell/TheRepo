from django.db import models


class Note(models.Model):

    """
Represents a single sticky note created by the user.

Each note contains a title, body content, and timestamps
indicating when it was created and last modified.
    """

    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
