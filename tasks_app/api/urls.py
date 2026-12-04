"""URL routes for the task endpoints."""
from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    AssignedTaskListView, CommentDeleteView, CommentListCreateView,
    ReviewingTaskListView, TaskViewSet,
)

router = DefaultRouter()
router.register('tasks', TaskViewSet)

urlpatterns = [
    path('tasks/assigned-to-me/', AssignedTaskListView.as_view()),
    path('tasks/reviewing/', ReviewingTaskListView.as_view()),
    path('tasks/<int:task_id>/comments/', CommentListCreateView.as_view()),
    path(
        'tasks/<int:task_id>/comments/<int:comment_id>/',
        CommentDeleteView.as_view(),
    ),
] + router.urls
