"""Cart and CartItem models — one active cart per customer."""
from django.db import models
from django.conf import settings
from apps.common.models import BaseModel
from apps.products.models import Product


class Cart(BaseModel):
    """Each customer has exactly one cart."""
    customer = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cart")

    class Meta:
        db_table = "carts"

    def __str__(self):
        return f"Cart({self.customer.email})"

    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.items.select_related("product").all())

    @property
    def total_items(self):
        return sum(item.quantity for item in self.items.all())


class CartItem(BaseModel):
    """A single product line within a cart."""
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="cart_items")
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = "cart_items"
        unique_together = ("cart", "product")

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"

    @property
    def subtotal(self):
        return round(self.product.discounted_price * self.quantity, 2)
