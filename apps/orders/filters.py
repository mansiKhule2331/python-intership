"""Filtering support for orders: status, date range, customer, payment status."""
import django_filters
from .models import Order


class OrderFilter(django_filters.FilterSet):
    order_status = django_filters.ChoiceFilter(choices=Order.OrderStatus.choices)
    payment_status = django_filters.ChoiceFilter(choices=Order.PaymentStatus.choices)
    date_from = django_filters.DateFilter(field_name="created_at", lookup_expr="date__gte")
    date_to = django_filters.DateFilter(field_name="created_at", lookup_expr="date__lte")
    customer = django_filters.UUIDFilter(field_name="customer__id")

    class Meta:
        model = Order
        fields = ["order_status", "payment_status", "date_from", "date_to", "customer"]
