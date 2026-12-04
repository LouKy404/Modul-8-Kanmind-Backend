"""Database models for the boards app."""
from django.conf import settings
from django.db import models


class Board(models.Model):
    """Kanban board that belongs to one owner and is shared with members."""

    title = models.CharField(max_length=255)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_boards',
    )
    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='boards',
        blank=True,
    )

    class Meta:
        verbose_name = 'Board'
        verbose_name_plural = 'Boards'
        ordering = ['title']

    def __str__(self):
        """Return the title of the board."""
        return self.title
