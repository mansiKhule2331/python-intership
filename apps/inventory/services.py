"""Inventory business logic — keeps Product.stock_quantity, Inventory and InventoryLog in sync."""
from django.db import transaction
from rest_framework.exceptions import ValidationError
from .models import Inventory, InventoryLog
from apps.products.models import Product


class InventoryService:
    @staticmethod
    @transaction.atomic
    def adjust_stock(product: Product, change: int, reason: str = "") -> Product:
        new_qty = product.stock_quantity + change
        if new_qty < 0:
            raise ValidationError("Stock adjustment would result in negative inventory.")

        product.stock_quantity = new_qty
        product.save(update_fields=["stock_quantity", "updated_at"])

        inventory, _ = Inventory.objects.get_or_create(product=product)
        inventory.quantity = new_qty
        inventory.save(update_fields=["quantity", "updated_at"])

        InventoryLog.objects.create(product=product, change=change, reason=reason)
        return product

    @staticmethod
    def low_stock_report():
        from django.conf import settings
        return Product.objects.filter(stock_quantity__lte=settings.LOW_STOCK_THRESHOLD, is_active=True)

    @staticmethod
    def out_of_stock_report():
        return Product.objects.filter(stock_quantity=0, is_active=True)
