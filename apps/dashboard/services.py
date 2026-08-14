"""Aggregation logic backing the dashboard summary endpoint."""
from django.conf import settings
from django.db.models import Sum
from django.utils import timezone
from apps.authentication.models import User
from apps.products.models import Product
from apps.orders.models import Order


class DashboardService:
    @staticmethod
    def get_summary() -> dict:
        today = timezone.now().date()
        today_orders = Order.objects.filter(created_at__date=today)

        return {
            "total_customers": User.objects.filter(role=User.Role.CUSTOMER).count(),
            "total_products": Product.objects.filter(is_active=True).count(),
            "total_orders": Order.objects.count(),
            "pending_orders": Order.objects.filter(order_status=Order.OrderStatus.PENDING).count(),
            "total_revenue": float(
                Order.objects.filter(payment_status=Order.PaymentStatus.PAID)
                .aggregate(total=Sum("total_amount"))["total"] or 0
            ),
            "todays_sales": float(today_orders.aggregate(total=Sum("total_amount"))["total"] or 0),
            "todays_orders_count": today_orders.count(),
            "out_of_stock_products": Product.objects.filter(stock_quantity=0, is_active=True).count(),
            "low_stock_products": Product.objects.filter(
                stock_quantity__lte=settings.LOW_STOCK_THRESHOLD, is_active=True
            ).count(),
        }
