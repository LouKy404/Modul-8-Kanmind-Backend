"""Custom permissions for access to tasks and comments."""
from django.shortcuts import get_object_or_404
from rest_framework.permissions import BasePermission

from boards_app.api.permissions import is_board_member
from tasks_app.models import Task


class IsTaskBoardMemberOrCreator(BasePermission):
    """Members may update a task, creator or board owner may delete it."""

    def has_object_permission(self, request, view, obj):
        """Check access to a single task depending on the HTTP method."""
        if request.method == 'DELETE':
            return request.user in (obj.created_by, obj.board.owner)
        return is_board_member(request.user, obj.board)


class IsTaskBoardMember(BasePermission):
    """Only members of the task's board may read or write its comments."""

    def has_permission(self, request, view):
        """Load the task from the URL and check the board membership."""
        task = get_object_or_404(Task, pk=view.kwargs['task_id'])
        return is_board_member(request.user, task.board)


class IsCommentAuthor(BasePermission):
    """Only the author may delete a comment."""

    def has_object_permission(self, request, view, obj):
        """Check if the logged-in user wrote the comment."""
        return obj.author == request.user
