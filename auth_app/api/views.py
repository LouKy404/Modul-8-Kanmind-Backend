"""API views for registration and login."""
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .serializers import (
    EmailQuerySerializer,
    LoginSerializer,
    RegistrationSerializer,
    UserSerializer,
)

User = get_user_model()


def build_auth_response(user):
    """Return the token and user data as documented for auth endpoints."""
    token, _ = Token.objects.get_or_create(user=user)
    return {
        'token': token.key,
        'fullname': user.fullname,
        'email': user.email,
        'user_id': user.id,
    }


class RegistrationView(generics.GenericAPIView):
    """Register a new user and return an auth token."""

    serializer_class = RegistrationSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        """Create the user and respond with 201 and the token."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        data = build_auth_response(user)
        return Response(data, status=status.HTTP_201_CREATED)


class LoginView(generics.GenericAPIView):
    """Log a user in with email and password and return an auth token."""

    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        """Check the credentials and respond with 200 and the token."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        data = build_auth_response(user)
        return Response(data, status=status.HTTP_200_OK)


class EmailCheckView(generics.GenericAPIView):
    """Return the user that belongs to a given email address."""

    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Validate the email parameter and respond with the matching user."""
        query = EmailQuerySerializer(data=request.query_params)
        query.is_valid(raise_exception=True)
        email = query.validated_data['email']
        user = get_object_or_404(self.get_queryset(), email=email)
        serializer = self.get_serializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)
