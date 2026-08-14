"""Tests for the staff app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User


@pytest.fixture
def admin_client(db):
    client = APIClient()
    admin = User.objects.create_user(username="admin", email="admin@x.com", password="Pass1234", role="ADMIN")
    client.force_authenticate(user=admin)
    return client


@pytest.mark.django_db
def test_admin_can_create_delivery_staff(admin_client):
    url = reverse("staff:staff-list")
    payload = {
        "username": "rider1", "email": "rider1@x.com", "password": "Pass1234",
        "first_name": "Ravi", "role": "DELIVERY_STAFF",
    }
    response = admin_client.post(url, payload)
    assert response.status_code == status.HTTP_201_CREATED
    assert User.objects.filter(email="rider1@x.com", role="DELIVERY_STAFF").exists()
