from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db import transaction, IntegrityError
from .models import User
from .serializers import UserSignupSerializer, UserResponseSerializer
import logging

logger = logging.getLogger(__name__)


class SignUpView(APIView):
    """
    API view to handle user signup.
    
    POST /auth/signup
    """
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        """
        Create a new user account.
        
        Expected payload:
        {
            "username": "john.doe",
            "rank": "Officer1",
            "email": "john.doe@example.com",
            "unitname": "IGD",
            "mobileNo": "+919595422695",
            "personalNo": "+919863758455",
            "designation": "sr eng",
            "phoneNo": "+95867816686"
        }
        """
        serializer = UserSignupSerializer(data=request.data)
        if not serializer.is_valid():
            errors = serializer.errors

            # Build normalized error response with codes
            normalized = []
            for field, field_errors in errors.items():  # type: ignore[attr-defined]
                for err in field_errors:
                    message = str(err)
                    code = 'validation_error'
                    if field == 'username' and 'exists' in message:
                        code = 'username_conflict'
                    elif field == 'email' and 'registered' in message:
                        code = 'email_conflict'
                    elif 'required' in message.lower():
                        code = 'missing_field'
                    elif 'Passwords do not match' in message:
                        code = 'password_mismatch'
                    normalized.append({
                        'field': field,
                        'message': message,
                        'code': code
                    })
            # If any conflict, choose highest severity HTTP status (409 over 400)
            if any(item['code'].endswith('conflict') for item in normalized):
                http_status = status.HTTP_409_CONFLICT
            else:
                http_status = status.HTTP_400_BAD_REQUEST
            return Response({'errors': normalized}, status=http_status)

        try:
            with transaction.atomic():
                user = serializer.save()
        except IntegrityError as ie:
            logger.warning(f"IntegrityError on signup: {ie}")
            return Response({'errors': [{'field': 'username/email', 'message': 'Duplicate value', 'code': 'conflict'}]}, status=status.HTTP_409_CONFLICT)
        except Exception as e:  # pragma: no cover
            logger.exception("Unexpected error during signup")
            return Response({'error': 'Internal server error'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        response_serializer = UserResponseSerializer(user)
        payload = response_serializer.data
        payload['message'] = 'User created successfully.'
        return Response(payload, status=status.HTTP_201_CREATED)