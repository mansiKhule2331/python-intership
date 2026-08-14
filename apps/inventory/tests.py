"""Tests for the inventory app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User
from apps.categories.models import Category
from apps.products.models import Product
from apps.inventory.models import Inventory


@pytest.fixture
def admin_client(db):
    client = APIClient()
    admin = User.objects.create_user(username="admin", email="admin@x.com", password="Pass1234", role="ADMIN")
    client.force_authenticate(user=admin)
    return client


@pytest.fixture
def product(db):
    category = Category.objects.create(name="Grains", slug="grains")
    return Product.objects.create(name="Wheat Flour", category=category, price=60, stock_quantity=20, barcode="WF001")


@pytest.mark.django_db
def test_adjust_stock(admin_client, product):
    inventory = Inventory.objects.get(product=product)
    url = reverse("inventory:inventory-adjust-stock", args=[inventory.id])
    response = admin_client.patch(url, {"change": 30, "reason": "Restock"})
    assert response.status_code == status.HTTP_200_OK
    product.refresh_from_db()
    assert product.stock_quantity == 50
