"""Admin configuration for tasks and comments."""
from django.contrib import admin

from .models import Comment, Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Show tasks with their board, status and priority."""

    list_display = ['id', 'title', 'board', 'status', 'priority', 'due_date']
    list_filter = ['status', 'priority']
    search_fields = ['title', 'board__title']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Show comments with their task and author."""

    list_display = ['id', 'task', 'author', 'created_at']
    search_fields = ['content', 'author__email']
