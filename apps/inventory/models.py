"""Inventory tracking models."""
from django.db import models
from apps.common.models import BaseModel
from apps.products.models import Product


class Inventory(BaseModel):
    """Current inventory snapshot for a product (mirrors Product.stock_quantity for reporting)."""
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name="inventory")
    quantity = models.IntegerField(default=0)
    warehouse_location = models.CharField(max_length=120, blank=True)

    class Meta:
        db_table = "inventory"
        verbose_name_plural = "Inventory"

    def __str__(self):
        return f"{self.product.name}: {self.quantity}"


class InventoryLog(BaseModel):
    """Immutable ledger of every stock change (restock, sale, cancellation, correction)."""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="inventory_logs")
    change = models.IntegerField(help_text="Positive for stock added, negative for stock removed.")
    reason = models.CharField(max_length=255, blank=True)

    class Meta:
        db_table = "inventory_logs"
        ordering = ["-created_at"]

    def __str__(self):
        sign = "+" if self.change >= 0 else ""
        return f"{self.product.name}: {sign}{self.change} ({self.reason})"
