"""Views for the board endpoints."""
from django.db.models import Q
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from boards_app.models import Board
from .permissions import IsBoardMemberOrOwner
from .serializers import BoardListSerializer


class BoardViewSet(viewsets.ModelViewSet):
    """List, create, show, update and delete boards."""

    queryset = Board.objects.all()
    serializer_class = BoardListSerializer
    permission_classes = [IsAuthenticated & IsBoardMemberOrOwner]
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        """Show only the user's own boards in the list, all boards otherwise."""
        if self.action == 'list':
            user = self.request.user
            return Board.objects.filter(Q(owner=user) | Q(members=user)).distinct()
        return super().get_queryset()

    def perform_create(self, serializer):
        """Save the new board with the logged-in user as owner."""
        serializer.save(owner=self.request.user)