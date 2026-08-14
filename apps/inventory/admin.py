from django.contrib import admin
from .models import Inventory, InventoryLog


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ("product", "quantity", "warehouse_location", "updated_at")


@admin.register(InventoryLog)
class InventoryLogAdmin(admin.ModelAdmin):
    list_display = ("product", "change", "reason", "created_at")
    list_filter = ("reason",)
