"""Tests for the products app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User
from apps.categories.models import Category
from apps.products.models import Product


@pytest.fixture
def category(db):
    return Category.objects.create(name="Snacks", slug="snacks")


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
class TestProductCRUD:
    def test_admin_can_create_product(self, admin_client, category):
        url = reverse("products:product-list")
        payload = {
            "name": "Potato Chips", "category": str(category.id), "brand": "Lays",
            "price": "50.00", "stock_quantity": 100, "barcode": "1234567890123",
        }
        response = admin_client.post(url, payload)
        assert response.status_code == status.HTTP_201_CREATED

    def test_customer_cannot_create_product(self, customer_client, category):
        url = reverse("products:product-list")
        payload = {
            "name": "Potato Chips", "category": str(category.id),
            "price": "50.00", "stock_quantity": 100, "barcode": "1234567890124",
        }
        response = customer_client.post(url, payload)
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_low_stock_endpoint(self, admin_client, category):
        Product.objects.create(name="Salt", category=category, price=20, stock_quantity=2, barcode="999")
        url = reverse("products:product-low-stock")
        response = admin_client.get(url)
        assert response.status_code == status.HTTP_200_OK
