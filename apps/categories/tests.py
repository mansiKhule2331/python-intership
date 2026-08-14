"""Tests for the categories app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User
from apps.categories.models import Category


@pytest.fixture
def admin_client(db):
    client = APIClient()
    admin = User.objects.create_user(username="admin", email="admin@x.com", password="Pass1234", role="ADMIN")
    client.force_authenticate(user=admin)
    return client


@pytest.fixture
def customer_client(db):
    client = APIClient()
    customer = User.objects.create_user(username="cust", email="cust@x.com", password="Pass1234", role="CUSTOMER")
    client.force_authenticate(user=customer)
    return client


@pytest.mark.django_db
class TestCategoryCRUD:
    def test_admin_can_create_category(self, admin_client):
        url = reverse("categories:category-list")
        response = admin_client.post(url, {"name": "Dairy", "description": "Milk & cheese"})
        assert response.status_code == status.HTTP_201_CREATED

    def test_customer_cannot_create_category(self, customer_client):
        url = reverse("categories:category-list")
        response = customer_client.post(url, {"name": "Dairy"})
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_customer_can_list_categories(self, customer_client):
        Category.objects.create(name="Bakery", slug="bakery")
        url = reverse("categories:category-list")
        response = customer_client.get(url)
        assert response.status_code == status.HTTP_200_OK
