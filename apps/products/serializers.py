"""Serializers for the products (grocery items) app."""
from rest_framework import serializers
from .models import Product
from apps.categories.models import Category


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    discounted_price = serializers.FloatField(read_only=True)
    is_low_stock = serializers.BooleanField(read_only=True)
    is_out_of_stock = serializers.BooleanField(read_only=True)
    is_expiring_soon = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "name", "category", "category_name", "brand", "description",
            "price", "discount", "discounted_price", "stock_quantity", "unit",
            "expiry_date", "image", "barcode", "is_active",
            "is_low_stock", "is_out_of_stock", "is_expiring_soon",
            "created_at", "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_category(self, value):
        if not value.is_active:
            raise serializers.ValidationError("Cannot assign an inactive category.")
        return value


class ProductListSerializer(serializers.ModelSerializer):
    """Lighter-weight serializer for list views (catalog browsing)."""
    category_name = serializers.CharField(source="category.name", read_only=True)
    discounted_price = serializers.FloatField(read_only=True)

    class Meta:
        model = Product
        fields = ["id", "name", "category_name", "brand", "price", "discount",
                  "discounted_price", "stock_quantity", "unit", "image", "barcode"]
