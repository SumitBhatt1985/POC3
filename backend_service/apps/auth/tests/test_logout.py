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
    """Create a test user for logout tests."""
    return User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='TestPassword123!',
        rank='Officer',
        unitname='Test Unit',
        designation='Engineer'
    )


@pytest.mark.django_db
class TestLogout:
    """Test cases for the logout API endpoint."""
    
    def test_successful_logout_authenticated_user(self, client, test_user):
        """Test successful logout for authenticated user."""
        # First login the user
        client.force_authenticate(user=test_user)
        
        # Now test logout
        url = reverse('Auth:logout')
        response = client.post(url)
        
        assert response.status_code == status.HTTP_200_OK
        assert response.data['message'] == 'Successfully logged out.'
    
    def test_logout_unauthenticated_user(self, client):
        """Test logout fails for unauthenticated user."""
        url = reverse('Auth:logout')
        response = client.post(url)

        # JWT authentication returns 401 for unauthenticated users
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_logout_only_accepts_post(self, client, test_user):
        """Test that logout endpoint only accepts POST requests."""
        client.force_authenticate(user=test_user)
        url = reverse('Auth:logout')
        
        # Test GET request
        response = client.get(url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
        
        # Test PUT request
        response = client.put(url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
        
        # Test DELETE request
        response = client.delete(url)
        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
    
    def test_logout_response_format(self, client, test_user):
        """Test that logout response has correct format."""
        client.force_authenticate(user=test_user)
        url = reverse('Auth:logout')
        response = client.post(url)
        
        assert response.status_code == status.HTTP_200_OK
        assert 'message' in response.data
        assert isinstance(response.data['message'], str)
        assert len(response.data['message']) > 0
