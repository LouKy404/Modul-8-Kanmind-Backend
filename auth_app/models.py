"""Database models for the authentication app."""
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """User account with a unique email and a single full name field."""

    fullname = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    REQUIRED_FIELDS = ['email', 'fullname']

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['fullname']

    def __str__(self):
        """Return the full name and the email of the user."""
        return f'{self.fullname} ({self.email})'
