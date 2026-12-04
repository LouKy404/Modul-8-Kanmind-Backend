"""Serializers for registration, login and user representation."""
from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Compact user representation."""

    class Meta:
        model = User
        fields = ['id', 'email', 'fullname']


class RegistrationSerializer(serializers.ModelSerializer):
    """Validate registration data and create a new user."""

    repeated_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['fullname', 'email', 'password', 'repeated_password']
        extra_kwargs = {'password': {'write_only': True}}

    def validate(self, attrs):
        """Make sure both passwords are the same."""
        if attrs['password'] != attrs['repeated_password']:
            raise serializers.ValidationError(
                {'repeated_password': 'Passwords do not match.'}
            )
        return attrs

    def create(self, validated_data):
        """Create the user with the email as username."""
        validated_data.pop('repeated_password')
        return User.objects.create_user(
            username=validated_data['email'], **validated_data
        )


class LoginSerializer(serializers.Serializer):
    """Validate login credentials and prove the matching user."""

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        """Find the user by email and check the password."""
        user = User.objects.filter(email=attrs['email']).first()
        if user is None or not user.check_password(attrs['password']):
            raise serializers.ValidationError('Invalid email or password.')
        attrs['user'] = user
        return attrs


class EmailQuerySerializer(serializers.Serializer):
    """Validate the email query parameter of the email check."""

    email = serializers.EmailField()
