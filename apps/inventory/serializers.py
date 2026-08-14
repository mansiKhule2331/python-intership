from rest_framework import serializers
from .models import Inventory, InventoryLog


class InventorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    barcode = serializers.CharField(source="product.barcode", read_only=True)
    stock_quantity = serializers.IntegerField(source="product.stock_quantity", read_only=True)

    class Meta:
        model = Inventory
        fields = ["id", "product", "product_name", "barcode", "quantity", "stock_quantity",
                  "warehouse_location", "updated_at"]
        read_only_fields = ["id", "product", "product_name", "barcode", "stock_quantity", "updated_at"]


class InventoryLogSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = InventoryLog
        fields = ["id", "product", "product_name", "change", "reason", "created_at"]
        read_only_fields = fields


class StockUpdateSerializer(serializers.Serializer):
    """Adjusts a product's stock by a signed delta (e.g. +50 restock, -5 correction)."""
    change = serializers.IntegerField()
    reason = serializers.CharField(required=False, allow_blank=True, default="Manual adjustment")
