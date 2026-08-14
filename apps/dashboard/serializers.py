from rest_framework import serializers


class DashboardSummarySerializer(serializers.Serializer):
    total_customers = serializers.IntegerField()
    total_products = serializers.IntegerField()
    total_orders = serializers.IntegerField()
    pending_orders = serializers.IntegerField()
    total_revenue = serializers.FloatField()
    todays_sales = serializers.FloatField()
    todays_orders_count = serializers.IntegerField()
    out_of_stock_products = serializers.IntegerField()
    low_stock_products = serializers.IntegerField()
