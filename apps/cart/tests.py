"""Tests for the cart app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User
from apps.categories.models import Category
from apps.products.models import Product


@pytest.fixture
def customer_client(db):
    client = APIClient()
    customer = User.objects.create_user(username="cust", email="cust@x.com", password="Pass1234", role="CUSTOMER")
    client.force_authenticate(user=customer)
    return client, customer


@pytest.fixture
def product(db):
    category = Category.objects.create(name="Fruits", slug="fruits")
    return Product.objects.create(name="Apple", category=category, price=100, stock_quantity=50, barcode="APL001")


@pytest.mark.django_db
class TestCart:
    def test_add_item_to_cart(self, customer_client, product):
        client, _ = customer_client
        url = reverse("cart:cart-add")
        response = client.post(url, {"product": str(product.id), "quantity": 2})
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["quantity"] == 2

    def test_add_item_exceeding_stock_fails(self, customer_client, product):
        client, _ = customer_client
        url = reverse("cart:cart-add")
        response = client.post(url, {"product": str(product.id), "quantity": 999})
        assert response.status_code == status.HTTP_400_BAD_REQUEST
