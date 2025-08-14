from rest_framework import serializers
from rest_framework.response import Response
from rest_framework import status


class BaseSerializer(serializers.ModelSerializer):
    """
    Base serializer with common fields and functionality.
    """
    id = serializers.UUIDField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    class Meta:
        abstract = True


class PaginatedResponseSerializer(serializers.Serializer):
    """
    Serializer for paginated responses.
    """
    count = serializers.IntegerField()
    next = serializers.URLField(allow_null=True)
    previous = serializers.URLField(allow_null=True)
    results = serializers.ListField()


def create_response(data=None, message="Success", status_code=status.HTTP_200_OK):
    """
    Create a standardized API response.
    """
    response_data = {
        "success": 200 <= status_code < 300,
        "message": message,
        "data": data
    }
    return Response(response_data, status=status_code)


def create_error_response(message="Error occurred", status_code=status.HTTP_400_BAD_REQUEST, errors=None):
    """
    Create a standardized error response.
    """
    response_data = {
        "success": False,
        "message": message,
        "errors": errors
    }
    return Response(response_data, status=status_code)
