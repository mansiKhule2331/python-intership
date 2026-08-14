"""Lightweight output serializers for reporting endpoints (used for API-doc schema clarity)."""
from rest_framework import serializers


class DailySalesItemSerializer(serializers.Serializer):
    day = serializers.DateField()
    total_sales = serializers.FloatField()
    order_count = serializers.IntegerField()


class MonthlySalesItemSerializer(serializers.Serializer):
    month = serializers.DateField()
    total_sales = serializers.FloatField()
    order_count = serializers.IntegerField()


class TopSellingProductSerializer(serializers.Serializer):
    product__id = serializers.UUIDField()
    product__name = serializers.CharField()
    total_quantity_sold = serializers.IntegerField()
    total_revenue = serializers.FloatField()


class RevenueSummarySerializer(serializers.Serializer):
    total_revenue = serializers.FloatField()
    total_orders = serializers.IntegerField()
    total_tax_collected = serializers.FloatField()
    total_discount_given = serializers.FloatField()


class CustomerReportSerializer(serializers.Serializer):
    total_customers = serializers.IntegerField()
    active_customers_last_30_days = serializers.IntegerField()
    top_customers = serializers.ListField()


class InventoryReportSerializer(serializers.Serializer):
    low_stock_count = serializers.IntegerField()
    out_of_stock_count = serializers.IntegerField()
