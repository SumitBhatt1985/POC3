import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from apps.auth.models import User


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def test_user():
    """Create a test user for login tests."""
    return User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='TestPassword123!',
        rank='Officer',
        unitname='Test Unit',
        designation='Engineer'
    )


@pytest.fixture
def inactive_user():
    """Create an inactive test user."""
    user = User.objects.create_user(
        username='inactiveuser',
        email='inactive@example.com',
        password='TestPassword123!',
        rank='Officer',
        unitname='Test Unit',
        designation='Engineer'
    )
    user.status = False  # Custom status field
    user.save()
    return user


@pytest.mark.django_db
class TestLogin:
    """Test cases for the login API endpoint."""
    
    def test_successful_login_with_username(self, client, test_user):
        """Test successful login with username."""
        url = reverse('Auth:login')
        data = {
            'username': 'testuser',
            'password': 'TestPassword123!'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_200_OK
        assert response.data['message'] == 'Login successful'
        assert 'user' in response.data
        assert 'tokens' in response.data
        assert 'access' in response.data['tokens']
        assert 'refresh' in response.data['tokens']
        assert response.data['user']['username'] == 'testuser'
    
    def test_successful_login_with_email(self, client, test_user):
        """Test successful login with email."""
        url = reverse('Auth:login')
        data = {
            'username': 'test@example.com',  # Using email in username field
            'password': 'TestPassword123!'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_200_OK
        assert response.data['message'] == 'Login successful'
        assert 'user' in response.data
        assert 'tokens' in response.data
        assert response.data['user']['email'] == 'test@example.com'
    
    def test_login_invalid_username(self, client):
        """Test login with non-existent username."""
        url = reverse('Auth:login')
        data = {
            'username': 'nonexistent',
            'password': 'TestPassword123!'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert 'errors' in response.data
        assert any(error['code'] == 'invalid_credentials' for error in response.data['errors'])
    
    def test_login_invalid_email(self, client):
        """Test login with non-existent email."""
        url = reverse('Auth:login')
        data = {
            'username': 'nonexistent@example.com',
            'password': 'TestPassword123!'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert 'errors' in response.data
        assert any(error['code'] == 'invalid_credentials' for error in response.data['errors'])
    
    def test_login_wrong_password(self, client, test_user):
        """Test login with wrong password."""
        url = reverse('Auth:login')
        data = {
            'username': 'testuser',
            'password': 'WrongPassword123!'
        }

        response = client.post(url, data=data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert 'errors' in response.data
        # Check that it's an authentication failure
        error_messages = [error['message'] for error in response.data['errors']]
        assert any('invalid' in msg.lower() for msg in error_messages)

    def test_login_missing_username(self, client):
        """Test login without username."""
        url = reverse('Auth:login')
        data = {
            'password': 'TestPassword123!'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'errors' in response.data
        assert any(error['code'] == 'missing_field' for error in response.data['errors'])
    
    def test_login_missing_password(self, client):
        """Test login without password."""
        url = reverse('Auth:login')
        data = {
            'username': 'testuser'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'errors' in response.data
        assert any(error['code'] == 'missing_field' for error in response.data['errors'])
    
    def test_login_inactive_user(self, client, inactive_user):
        """Test login with inactive user."""
        url = reverse('Auth:login')
        data = {
            'username': 'inactiveuser',
            'password': 'TestPassword123!'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert 'errors' in response.data
        assert any(error['code'] == 'account_disabled' for error in response.data['errors'])
    
    def test_login_response_format(self, client, test_user):
        """Test that login response has correct format."""
        url = reverse('Auth:login')
        data = {
            'username': 'testuser',
            'password': 'TestPassword123!'
        }
        
        response = client.post(url, data=data, format='json')
        
        assert response.status_code == status.HTTP_200_OK
        
        # Check response structure
        assert 'message' in response.data
        assert 'user' in response.data
        assert 'tokens' in response.data
        
        # Check user data structure
        user_data = response.data['user']
        required_user_fields = ['userId', 'username', 'email', 'rank', 'unitname', 'designation']
        for field in required_user_fields:
            assert field in user_data
        
        # Check tokens structure
        tokens = response.data['tokens']
        assert 'access' in tokens
        assert 'refresh' in tokens
        assert isinstance(tokens['access'], str)
        assert isinstance(tokens['refresh'], str)
        assert len(tokens['access']) > 0
        assert len(tokens['refresh']) > 0
    
    def test_login_only_accepts_post(self, client):
        """Test that login endpoint only accepts POST requests."""
        url = reverse('Auth:login')
        
        # Test GET request
        response = client.get(url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
        
        # Test PUT request
        response = client.put(url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
        
        # Test DELETE request
        response = client.delete(url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
