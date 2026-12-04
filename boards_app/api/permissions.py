"""Custom permissions for access to boards."""
from rest_framework.permissions import BasePermission


def is_board_member(user, board):
    """Return True if the user owns the board or is one of its members."""
    return board.owner == user or board.members.filter(pk=user.pk).exists()


class IsBoardMemberOrOwner(BasePermission):
    """Members and the owner may read and update, only the owner may delete."""

    def has_object_permission(self, request, view, obj):
        """Check access to a single board depending on the HTTP method."""
        if request.method == 'DELETE':
            return obj.owner == request.user
        return is_board_member(request.user, obj)
