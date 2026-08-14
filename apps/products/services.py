"""Business logic layer for products: stock & alert queries."""
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .models import Product


class ProductService:
    @staticmethod
    def low_stock_products():
        return Product.objects.filter(stock_quantity__lte=settings.LOW_STOCK_THRESHOLD, is_active=True)

    @staticmethod
    def out_of_stock_products():
        return Product.objects.filter(stock_quantity=0, is_active=True)

    @staticmethod
    def expiring_soon_products():
        cutoff = timezone.now().date() + timedelta(days=settings.EXPIRY_ALERT_DAYS)
        return Product.objects.filter(expiry_date__isnull=False, expiry_date__lte=cutoff, is_active=True)

    @staticmethod
    def adjust_stock(product: Product, delta: int) -> Product:
        """Adjusts stock_quantity by delta (can be negative), never allowing it to go below zero."""
        new_qty = max(0, product.stock_quantity + delta)
        product.stock_quantity = new_qty
        product.save(update_fields=["stock_quantity", "updated_at"])
        return product
