"""Admin configuration for boards."""
from django.contrib import admin

from .models import Board


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    """Admin view for boards with a comfortable member selection."""

    list_display = ['id', 'title', 'owner']
    search_fields = ['title', 'owner__email']
    filter_horizontal = ['members']
