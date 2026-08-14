"""Product (Grocery Item) model."""
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.common.models import SoftDeleteModel
from apps.common.validators import validate_positive_price, validate_percentage
from apps.categories.models import Category


class Product(SoftDeleteModel):
    """A grocery item sold in the store."""
    name = models.CharField(max_length=200, db_index=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    brand = models.CharField(max_length=120, blank=True, db_index=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[validate_positive_price])
    discount = models.DecimalField(
        max_digits=5, decimal_places=2, default=0,
        validators=[validate_percentage],
        help_text="Discount percentage (0-100)",
    )
    stock_quantity = models.PositiveIntegerField(default=0, db_index=True)
    expiry_date = models.DateField(null=True, blank=True, db_index=True)
    image = models.ImageField(upload_to="products/", null=True, blank=True)
    barcode = models.CharField(max_length=64, unique=True, db_index=True)
    unit = models.CharField(max_length=30, default="pcs", help_text="e.g. kg, litre, pcs, dozen")

    class Meta:
        db_table = "products"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["name", "brand"]),
            models.Index(fields=["stock_quantity"]),
            models.Index(fields=["expiry_date"]),
        ]

    def __str__(self):
        return f"{self.name} ({self.barcode})"

    @property
    def discounted_price(self):
        return round(float(self.price) * (1 - float(self.discount) / 100), 2)

    @property
    def is_low_stock(self) -> bool:
        from django.conf import settings
        return self.stock_quantity <= settings.LOW_STOCK_THRESHOLD

    @property
    def is_out_of_stock(self) -> bool:
        return self.stock_quantity == 0

    @property
    def is_expiring_soon(self) -> bool:
        from django.conf import settings
        from django.utils import timezone
        from datetime import timedelta
        if not self.expiry_date:
            return False
        return self.expiry_date <= timezone.now().date() + timedelta(days=settings.EXPIRY_ALERT_DAYS)
