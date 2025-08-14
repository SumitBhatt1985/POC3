import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from apps.auth.models import User

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def signup_payload():
    return {
        "username": "john.doe",
        "password": "StrongPassw0rd!",
        "confirm_password": "StrongPassw0rd!",
        "rank": "Officer1",
        "email": "john.doe@example.com",
        "unitname": "IGD",
        "mobileNo": "+919595422695",
        "personalNo": "+919863758455",
        "designation": "sr eng",
        "phoneNo": "+95867816686"
    }

@pytest.mark.django_db
class TestSignup:
    endpoint = "/auth/signup/"  # hard-coded as reverse namespace not set

    def test_successful_signup(self, client, signup_payload):
        resp = client.post(self.endpoint, signup_payload, format='json')
        assert resp.status_code == 201, resp.content
        body = resp.json()
        assert body["username"] == signup_payload["username"]
        assert body["email"] == signup_payload["email"].lower()
        assert body["status"] == "ACTIVE"
        assert User.objects.filter(username=signup_payload["username"]).exists()

    def test_duplicate_username(self, client, signup_payload):
        client.post(self.endpoint, signup_payload, format='json')
        signup_payload["email"] = "other@example.com"
        resp = client.post(self.endpoint, signup_payload, format='json')
        assert resp.status_code == 409
        assert any(e.get('code') == 'username_conflict' for e in resp.json().get('errors', []))

    def test_password_mismatch(self, client, signup_payload):
        signup_payload["confirm_password"] = "Mismatch123!"
        resp = client.post(self.endpoint, signup_payload, format='json')
        assert resp.status_code == 400
        assert any(e.get('code') == 'password_mismatch' for e in resp.json().get('errors', []))

    def test_invalid_email(self, client, signup_payload):
        signup_payload["email"] = "bad-email"
        resp = client.post(self.endpoint, signup_payload, format='json')
        assert resp.status_code == 400
        assert any(e.get('field') == 'email' for e in resp.json().get('errors', []))
