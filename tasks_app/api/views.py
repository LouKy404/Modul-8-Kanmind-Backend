"""Views for the task endpoints."""
from django.shortcuts import get_object_or_404
from rest_framework import viewsets, generics
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import IsAuthenticated

from boards_app.api.permissions import is_board_member
from boards_app.models import Board
from tasks_app.models import Task
from .serializers import TaskSerializer, TaskUpdateSerializer
from .permissions import IsTaskBoardMemberOrCreator


class TaskViewSet(viewsets.ModelViewSet):
    """Create, update and delete tasks."""

    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated & IsTaskBoardMemberOrCreator]
    http_method_names = ['post', 'patch', 'delete', 'head', 'options']

    def get_serializer_class(self):
        """Use the update serializer for PATCH, the normal one otherwise."""
        if self.action == 'partial_update':
            return TaskUpdateSerializer
        return TaskSerializer

    def get_board(self, board_id):
        """Return the board from the request body or raise 400 or 404."""
        if not str(board_id).isdigit():
            raise ValidationError({'board': ['A valid board id is required.']})
        return get_object_or_404(Board, pk=board_id)

    def create(self, request, *args, **kwargs):
        """Check the board and the membership before validating the task."""
        board = self.get_board(request.data.get('board'))
        if not is_board_member(request.user, board):
            raise PermissionDenied('You are not a member of this board.')
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        """Save the new task with the logged-in user as creator."""
        serializer.save(created_by=self.request.user)

class AssignedTaskListView(generics.ListAPIView):
    """List all tasks the logged-in user is assigned to."""

    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Return only tasks where the user is the assignee."""
        return Task.objects.filter(assignee=self.request.user)


class ReviewingTaskListView(generics.ListAPIView):
    """List all tasks the logged-in user has to review."""

    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Return only tasks where the user is the reviewer."""
        return Task.objects.filter(reviewer=self.request.user)