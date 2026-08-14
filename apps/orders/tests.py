"""Tests for the orders app."""
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.authentication.models import User
from apps.categories.models import Category
from apps.products.models import Product
from apps.cart.models import Cart, CartItem


@pytest.fixture
def customer(db):
    return User.objects.create_user(username="cust", email="cust@x.com", password="Pass1234", role="CUSTOMER")


@pytest.fixture
def admin_user(db):
    return User.objects.create_user(username="admin", email="admin@x.com", password="Pass1234", role="ADMIN")


@pytest.fixture
def product(db):
    category = Category.objects.create(name="Grains", slug="grains")
    return Product.objects.create(name="Rice", category=category, price=200, stock_quantity=100, barcode="RIC001")


@pytest.mark.django_db
class TestOrderPlacement:
    def test_place_order_from_cart(self, customer, product):
        client = APIClient()
        client.force_authenticate(user=customer)
        cart = Cart.objects.create(customer=customer)
        CartItem.objects.create(cart=cart, product=product, quantity=3)

        url = reverse("orders:order-place")
        response = client.post(url, {"address": "123 Main St", "phone": "+919876543210"})
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["items"][0]["quantity"] == 3

        product.refresh_from_db()
        assert product.stock_quantity == 97

    def test_cannot_place_order_with_empty_cart(self, customer):
        client = APIClient()
        client.force_authenticate(user=customer)
        Cart.objects.create(customer=customer)
        url = reverse("orders:order-place")
        response = client.post(url, {"address": "123 Main St", "phone": "+919876543210"})
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_customer_cannot_see_others_orders(self, customer, admin_user, product):
        other = User.objects.create_user(username="other", email="other@x.com", password="Pass1234", role="CUSTOMER")
        client = APIClient()
        client.force_authenticate(user=other)
        cart = Cart.objects.create(customer=customer)
        CartItem.objects.create(cart=cart, product=product, quantity=1)

        client2 = APIClient()
        client2.force_authenticate(user=customer)
        order_resp = client2.post(reverse("orders:order-place"), {"address": "A", "phone": "+919876543210"})
        order_id = order_resp.data["id"]

        response = client.get(reverse("orders:order-detail", args=[order_id]))
        assert response.status_code == status.HTTP_404_NOT_FOUND
