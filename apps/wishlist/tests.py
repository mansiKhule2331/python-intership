"""Tests for the wishlist app."""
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
    return client


@pytest.fixture
def product(db):
    category = Category.objects.create(name="Fruits", slug="fruits")
    return Product.objects.create(name="Banana", category=category, price=40, stock_quantity=50, barcode="BAN001")


@pytest.mark.django_db
def test_add_and_prevent_duplicate_wishlist_item(customer_client, product):
    url = reverse("wishlist:wishlist-list")
    response = customer_client.post(url, {"product": str(product.id)})
    assert response.status_code == status.HTTP_201_CREATED

    response2 = customer_client.post(url, {"product": str(product.id)})
    assert response2.status_code == status.HTTP_400_BAD_REQUEST
