"""Tests for the reports app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User


@pytest.mark.django_db
def test_revenue_report_admin_only():
    client = APIClient()
    admin = User.objects.create_user(username="admin", email="admin@x.com", password="Pass1234", role="ADMIN")
    client.force_authenticate(user=admin)
    response = client.get(reverse("reports:revenue"))
    assert response.status_code == status.HTTP_200_OK
    assert "total_revenue" in response.data
