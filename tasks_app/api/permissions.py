"""Custom permissions for access to tasks."""
from rest_framework.permissions import BasePermission

from boards_app.api.permissions import is_board_member


class IsTaskBoardMemberOrCreator(BasePermission):
    """Board members may update a task, only creator or board owner may delete."""

    def has_object_permission(self, request, view, obj):
        """Check access to a single task depending on the HTTP method."""
        if request.method == 'DELETE':
            return request.user in (obj.created_by, obj.board.owner)
        return is_board_member(request.user, obj.board)