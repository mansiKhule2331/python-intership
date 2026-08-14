"""Tests for the authentication app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User


@pytest.fixture
def api_client():
    return APIClient()


@pytest.mark.django_db
class TestCustomerRegistration:
    def test_register_customer_success(self, api_client):
        url = reverse("authentication:register-customer")
        payload = {
            "username": "johndoe", "email": "john@example.com",
            "password": "StrongPass123", "confirm_password": "StrongPass123",
            "first_name": "John", "last_name": "Doe", "phone_number": "+919876543210",
        }
        response = api_client.post(url, payload)
        assert response.status_code == status.HTTP_201_CREATED
        assert User.objects.filter(email="john@example.com", role="CUSTOMER").exists()

    def test_register_password_mismatch(self, api_client):
        url = reverse("authentication:register-customer")
        payload = {
            "username": "johndoe", "email": "john@example.com",
            "password": "StrongPass123", "confirm_password": "Mismatch123",
        }
        response = api_client.post(url, payload)
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestLogin:
    def test_login_success(self, api_client):
        User.objects.create_user(username="jane", email="jane@example.com", password="StrongPass123")
        url = reverse("authentication:login")
        response = api_client.post(url, {"email": "jane@example.com", "password": "StrongPass123"})
        assert response.status_code == status.HTTP_200_OK
        assert "access" in response.data["data"]

    def test_login_invalid_credentials(self, api_client):
        url = reverse("authentication:login")
        response = api_client.post(url, {"email": "nouser@example.com", "password": "wrong"})
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestProfile:
    def test_profile_requires_auth(self, api_client):
        url = reverse("authentication:profile")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_profile_authenticated(self, api_client):
        user = User.objects.create_user(username="jane", email="jane@example.com", password="StrongPass123")
        api_client.force_authenticate(user=user)
        url = reverse("authentication:profile")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == "jane@example.com"
