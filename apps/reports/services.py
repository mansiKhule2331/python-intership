"""Reporting/analytics aggregation logic — daily/monthly sales, top products, revenue, etc."""
from django.db.models import Sum, Count, F
from django.db.models.functions import TruncDate, TruncMonth
from django.utils import timezone
from datetime import timedelta

from apps.orders.models import Order, OrderItem
from apps.authentication.models import User
from apps.inventory.services import InventoryService


class ReportService:
    @staticmethod
    def daily_sales(days: int = 30):
        since = timezone.now().date() - timedelta(days=days)
        return (
            Order.objects.filter(created_at__date__gte=since, payment_status=Order.PaymentStatus.PAID)
            .annotate(day=TruncDate("created_at"))
            .values("day")
            .annotate(total_sales=Sum("total_amount"), order_count=Count("id"))
            .order_by("day")
        )

    @staticmethod
    def monthly_sales(months: int = 12):
        since = timezone.now().date() - timedelta(days=30 * months)
        return (
            Order.objects.filter(created_at__date__gte=since, payment_status=Order.PaymentStatus.PAID)
            .annotate(month=TruncMonth("created_at"))
            .values("month")
            .annotate(total_sales=Sum("total_amount"), order_count=Count("id"))
            .order_by("month")
        )

    @staticmethod
    def top_selling_products(limit: int = 10):
        return (
            OrderItem.objects.values("product__id", "product__name")
            .annotate(total_quantity_sold=Sum("quantity"), total_revenue=Sum(F("unit_price") * F("quantity")))
            .order_by("-total_quantity_sold")[:limit]
        )

    @staticmethod
    def revenue_summary():
        paid = Order.objects.filter(payment_status=Order.PaymentStatus.PAID)
        return {
            "total_revenue": float(paid.aggregate(total=Sum("total_amount"))["total"] or 0),
            "total_orders": paid.count(),
            "total_tax_collected": float(paid.aggregate(total=Sum("tax_amount"))["total"] or 0),
            "total_discount_given": float(paid.aggregate(total=Sum("discount_amount"))["total"] or 0),
        }

    @staticmethod
    def customer_report():
        return {
            "total_customers": User.objects.filter(role=User.Role.CUSTOMER).count(),
            "active_customers_last_30_days": Order.objects.filter(
                created_at__gte=timezone.now() - timedelta(days=30)
            ).values("customer").distinct().count(),
            "top_customers": list(
                Order.objects.filter(payment_status=Order.PaymentStatus.PAID)
                .values("customer__id", "customer__email")
                .annotate(total_spent=Sum("total_amount"), orders_count=Count("id"))
                .order_by("-total_spent")[:10]
            ),
        }

    @staticmethod
    def inventory_report():
        return {
            "low_stock_count": InventoryService.low_stock_report().count(),
            "out_of_stock_count": InventoryService.out_of_stock_report().count(),
        }
