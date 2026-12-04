"""Serializers for the task endpoints."""
from django.contrib.auth import get_user_model
from rest_framework import serializers

from auth_app.api.serializers import UserSerializer
from boards_app.api.permissions import is_board_member
from boards_app.models import Board
from tasks_app.models import Comment, Task


User = get_user_model()


def check_board_member(user, board, field_name):
    """Raise a validation error if the user is set but not on the board."""
    if user is not None and not is_board_member(user, board):
        raise serializers.ValidationError(
            {field_name: 'This user is not a member of the board.'}
        )


class BoardTaskSerializer(serializers.ModelSerializer):
    """Task as it is shown inside the board detail view."""

    assignee = UserSerializer(read_only=True)
    reviewer = UserSerializer(read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'status', 'priority',
            'assignee', 'reviewer', 'due_date', 'comments_count',
        ]

    def get_comments_count(self, obj):
        """Return the number of comments on the task."""
        return obj.comments.count()


class TaskSerializer(BoardTaskSerializer):
    """Task including its board, used for creating tasks."""

    assignee_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='assignee',
        write_only=True, required=False, allow_null=True,
    )
    reviewer_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='reviewer',
        write_only=True, required=False, allow_null=True,
    )

    class Meta:
        model = Task
        fields = [
            'id', 'board', 'title', 'description', 'status', 'priority',
            'assignee', 'reviewer', 'assignee_id', 'reviewer_id',
            'due_date', 'comments_count',
        ]

    def validate(self, attrs):
        """Make sure assignee and reviewer are members of the board."""
        board = self.instance.board if self.instance else attrs['board']
        check_board_member(attrs.get('assignee'), board, 'assignee_id')
        check_board_member(attrs.get('reviewer'), board, 'reviewer_id')
        return attrs


class TaskUpdateSerializer(TaskSerializer):
    """Task for partial updates, the board cannot be changed."""

    board = serializers.PrimaryKeyRelatedField(
        queryset=Board.objects.all(), write_only=True, required=False
    )

    class Meta:
        model = Task
        fields = [
            'id', 'board', 'title', 'description', 'status', 'priority',
            'assignee', 'reviewer', 'assignee_id', 'reviewer_id', 'due_date',
        ]

    def validate_board(self, value):
        """Allow only the current board, a task cannot be moved."""
        if value != self.instance.board:
            raise serializers.ValidationError(
                'The board of a task cannot be changed.'
            )
        return value


class CommentSerializer(serializers.ModelSerializer):
    """Comment with the author's full name as plain text."""

    author = serializers.CharField(source='author.fullname', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'created_at', 'author', 'content']
