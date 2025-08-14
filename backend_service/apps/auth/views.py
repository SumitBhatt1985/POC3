from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.authtoken.models import Token
from django.contrib.auth import logout as django_logout, authenticate
from django.db import transaction, IntegrityError
from .models import User
from .serializers import UserSignupSerializer, UserResponseSerializer, UserLoginSerializer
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


class LoginView(APIView):
    """
    API view to handle user login with JWT tokens.
    
    POST /auth/login/
    """
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        """
        Authenticate user and return JWT tokens.
        
        Expected payload:
        {
            "username": "john.doe" or "john.doe@example.com",
            "password": "StrongPassw0rd!"
        }
        """
        serializer = UserLoginSerializer(data=request.data)
        if not serializer.is_valid():
            errors = serializer.errors
            
            # Build normalized error response
            normalized = []
            for field, field_errors in errors.items():
                for err in field_errors:
                    message = str(err)
                    code = 'validation_error'
                    if 'Invalid' in message and ('username' in message or 'password' in message or 'email' in message):
                        code = 'invalid_credentials'
                    elif 'required' in message.lower():
                        code = 'missing_field'
                    elif 'disabled' in message or 'inactive' in message:
                        code = 'account_disabled'
                    
                    normalized.append({
                        'field': field,
                        'message': message,
                        'code': code
                    })
            
            # Use 401 for authentication failures (invalid credentials/disabled accounts)
            auth_failure_keywords = ['invalid', 'disabled', 'inactive']
            is_auth_failure = any(
                any(keyword in item['message'].lower() for keyword in auth_failure_keywords)
                for item in normalized
            )
            
            http_status = status.HTTP_401_UNAUTHORIZED if is_auth_failure else status.HTTP_400_BAD_REQUEST
                
            return Response({'errors': normalized}, status=http_status)

        try:
            # Get validated user from serializer
            user = serializer.validated_data['user']
            
            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            access_token = refresh.access_token
            
            # Prepare user data for response
            user_serializer = UserResponseSerializer(user)
            
            return Response({
                'message': 'Login successful',
                'user': user_serializer.data,
                'tokens': {
                    'access': str(access_token),
                    'refresh': str(refresh),
                }
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            logger.exception("Unexpected error during login")
            return Response({
                'error': 'An error occurred during login'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LogoutView(APIView):
    """
    API view to handle user logout.
    
    POST /auth/logout/
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Logout the current user by invalidating their session/token.
        
        For token-based authentication, this would delete the user's token.
        For session-based authentication, this clears the session.
        """
        try:
            # If using Token authentication, delete the token
            if hasattr(request.user, 'auth_token'):
                request.user.auth_token.delete()
            
            # Clear the session if using session authentication
            django_logout(request)
            
            return Response({
                'message': 'Successfully logged out.'
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            logger.exception("Error during logout")
            return Response({
                'error': 'An error occurred during logout.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)