from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .models import User
import re
from typing import Any, Dict


class UserSignupSerializer(serializers.ModelSerializer):
    """Serializer for user signup with validation and password handling."""
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    confirm_password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = [
            'username', 'password', 'confirm_password', 'rank', 'email', 'unitname',
            'mobileNo', 'personalNo', 'designation', 'phoneNo', 'status'
        ]
        extra_kwargs = {
            'username': {'required': True},
            'rank': {'required': True},
            'email': {'required': True},
            'unitname': {'required': True},
            'mobileNo': {'required': True},
            'personalNo': {'required': True},
            'designation': {'required': True},
            'phoneNo': {'required': True},
            'status': {'required': False, 'default': True},
        }

    def validate_email(self, value: str) -> str:
        """Validate email format and uniqueness."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already registered")
        
        # Basic email format validation
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, value):
            raise serializers.ValidationError("Invalid email format")
        
        return value

    def validate_username(self, value: str) -> str:
        """Validate username uniqueness."""
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists")
        return value

    def validate_mobileNo(self, value: str) -> str:
        """Validate mobile number format."""
        # Remove any non-digit characters for validation
        digits_only = re.sub(r'\D', '', value)
        if len(digits_only) < 10 or len(digits_only) > 15:
            raise serializers.ValidationError("Invalid mobile number format")
        return value

    def validate_phoneNo(self, value: str) -> str:
        """Validate phone number format."""
        # Remove any non-digit characters for validation
        digits_only = re.sub(r'\D', '', value)
        if len(digits_only) < 10 or len(digits_only) > 15:
            raise serializers.ValidationError("Invalid phone number format")
        return value

    def validate(self, attrs: Dict[str, Any]) -> Dict[str, Any]:
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({'confirm_password': 'Passwords do not match'})
        try:
            validate_password(attrs['password'])
        except ValidationError as e:
            raise serializers.ValidationError({'password': list(e.messages)})
        return attrs

    def create(self, validated_data: Dict[str, Any]) -> User:
        password = validated_data.pop('password')
        validated_data.pop('confirm_password', None)
        # Normalize email
        validated_data['email'] = validated_data['email'].lower()
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserResponseSerializer(serializers.ModelSerializer):
    """
    Serializer for user response data.
    """
    userId = serializers.UUIDField(source='id', read_only=True)
    status = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'userId', 'username', 'rank', 'email', 'unitname',
            'mobileNo', 'personalNo', 'designation', 'phoneNo', 'status'
        ]

    def get_status(self, obj: User) -> str:
        """Return status as ACTIVE/INACTIVE."""
        return "ACTIVE" if obj.status else "INACTIVE"