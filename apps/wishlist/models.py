"""Wishlist model — customers can save products for later."""
from django.db import models
from django.conf import settings
from apps.common.models import BaseModel
from apps.products.models import Product


class WishlistItem(BaseModel):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="wishlist_items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="wishlisted_by")

    class Meta:
        db_table = "wishlist_items"
        unique_together = ("customer", "product")

    def __str__(self):
        return f"{self.customer.email} -> {self.product.name}"
