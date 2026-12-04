"""Views for the board endpoints."""
from django.db.models import Q
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from boards_app.models import Board
from .permissions import IsBoardMemberOrOwner
from .serializers import (
    BoardDetailSerializer, BoardListSerializer, BoardUpdateSerializer,
)


class BoardViewSet(viewsets.ModelViewSet):
    """List, create, show, update and delete boards."""

    queryset = Board.objects.all()
    serializer_class = BoardListSerializer
    permission_classes = [IsAuthenticated & IsBoardMemberOrOwner]
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        """List only the user's boards, use all boards for other actions."""
        if self.action == 'list':
            user = self.request.user
            return Board.objects.filter(
                Q(owner=user) | Q(members=user)
            ).distinct()
        return super().get_queryset()

    def get_serializer_class(self):
        """Pick the serializer that matches the current action."""
        if self.action == 'retrieve':
            return BoardDetailSerializer
        if self.action == 'partial_update':
            return BoardUpdateSerializer
        return BoardListSerializer

    def perform_create(self, serializer):
        """Save the new board with the logged-in user as owner."""
        serializer.save(owner=self.request.user)
