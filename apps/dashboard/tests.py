"""Tests for the dashboard app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User


@pytest.mark.django_db
def test_dashboard_summary_requires_admin():
    client = APIClient()
    customer = User.objects.create_user(username="cust", email="cust@x.com", password="Pass1234", role="CUSTOMER")
    client.force_authenticate(user=customer)
    response = client.get(reverse("dashboard:summary"))
    assert response.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
def test_dashboard_summary_for_admin():
    client = APIClient()
    admin = User.objects.create_user(username="admin", email="admin@x.com", password="Pass1234", role="ADMIN")
    client.force_authenticate(user=admin)
    response = client.get(reverse("dashboard:summary"))
    assert response.status_code == status.HTTP_200_OK
    assert "total_customers" in response.data
