"""Signal handlers for the products app — keeps the inventory ledger in sync."""
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Product


@receiver(post_save, sender=Product)
def create_inventory_record(sender, instance, created, **kwargs):
    """When a new product is created, create a matching Inventory record."""
    if created:
        from apps.inventory.models import Inventory
        Inventory.objects.get_or_create(product=instance, defaults={"quantity": instance.stock_quantity})
