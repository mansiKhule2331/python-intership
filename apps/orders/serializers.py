"""Serializers for the orders app."""
from rest_framework import serializers
from .models import Order, OrderItem, OrderStatusHistory


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    line_total = serializers.FloatField(read_only=True)

    class Meta:
        model = OrderItem
        fields = ["id", "product", "product_name", "quantity", "unit_price", "discount", "line_total"]
        read_only_fields = fields


class OrderStatusHistorySerializer(serializers.ModelSerializer):
    changed_by_email = serializers.CharField(source="changed_by.email", read_only=True, default=None)

    class Meta:
        model = OrderStatusHistory
        fields = ["id", "status", "changed_by_email", "note", "created_at"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    status_history = OrderStatusHistorySerializer(many=True, read_only=True)
    customer_email = serializers.CharField(source="customer.email", read_only=True)

    class Meta:
        model = Order
        fields = [
            "id", "order_number", "customer", "customer_email", "delivery_staff", "address", "phone",
            "items", "subtotal_amount", "discount_amount", "tax_amount", "total_amount",
            "order_status", "payment_status", "notes", "status_history", "created_at", "updated_at",
        ]
        read_only_fields = [f for f in fields if f not in ("delivery_staff", "notes")]


class PlaceOrderSerializer(serializers.Serializer):
    """Input serializer for placing an order from the current cart."""
    address = serializers.CharField()
    phone = serializers.CharField(max_length=15)
    notes = serializers.CharField(required=False, allow_blank=True, default="")


class UpdateOrderStatusSerializer(serializers.Serializer):
    order_status = serializers.ChoiceField(choices=Order.OrderStatus.choices)
    note = serializers.CharField(required=False, allow_blank=True, default="")


class AssignDeliveryStaffSerializer(serializers.Serializer):
    delivery_staff = serializers.UUIDField()
