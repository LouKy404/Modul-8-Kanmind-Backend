"""Serializers for the board endpoints."""
from django.contrib.auth import get_user_model
from rest_framework import serializers

from boards_app.models import Board

User = get_user_model()


class BoardListSerializer(serializers.ModelSerializer):
    """Board overview with counters, used for the list and for creating."""

    members = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), many=True, write_only=True
    )
    owner_id = serializers.IntegerField(source='owner.id', read_only=True)
    member_count = serializers.SerializerMethodField()
    ticket_count = serializers.SerializerMethodField()
    tasks_to_do_count = serializers.SerializerMethodField()
    tasks_high_prio_count = serializers.SerializerMethodField()

    class Meta:
        model = Board
        fields = [
            'id', 'title', 'members', 'member_count', 'ticket_count',
            'tasks_to_do_count', 'tasks_high_prio_count', 'owner_id',
        ]

    def get_member_count(self, obj):
        """Return the number of members of the board."""
        return obj.members.count()

    def get_ticket_count(self, obj):
        """Return the number of all tasks on the board."""
        return obj.tasks.count()

    def get_tasks_to_do_count(self, obj):
        """Return the number of tasks with the status to-do."""
        return obj.tasks.filter(status='to-do').count()

    def get_tasks_high_prio_count(self, obj):
        """Return the number of tasks with high priority."""
        return obj.tasks.filter(priority='high').count()