from rest_framework import generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .serializers import create_response


class BaseAPIView(generics.GenericAPIView):
    """
    Base API view with common functionality for all views.
    """
    permission_classes = [permissions.IsAuthenticated]

    def handle_exception(self, exc):
        """
        Handle exceptions and return standardized error responses.
        """
        response = super().handle_exception(exc)
        if hasattr(response, 'data'):
            custom_response_data = {
                "success": False,
                "message": "An error occurred",
                "errors": response.data
            }
            response.data = custom_response_data
        return response


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def health_check(request):
    """
    Health check endpoint for the service.
    """
    return create_response(
        data={"status": "healthy", "service": "backend_service"},
        message="Service is running successfully"
    )


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def api_info(request):
    """
    API information endpoint.
    """
    return create_response(
        data={
            "name": "Backend Service API",
            "version": "1.0.0",
            "description": "Microservice Backend API for POC3 Application",
            "endpoints": {
                "health": "/api/v1/core/health/",
                "docs": "/api/docs/",
                "schema": "/api/schema/",
                "auth": "/api/v1/auth/",
                "products": "/api/v1/products/"
            }
        },
        message="API information retrieved successfully"
    )
