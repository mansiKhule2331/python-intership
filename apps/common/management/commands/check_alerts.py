"""
Management command to check for low-stock and near-expiry products.
Intended to be run via a scheduled cron job / Celery beat task.

Usage: python manage.py check_alerts
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from django.conf import settings
from apps.products.models import Product


class Command(BaseCommand):
    help = "Reports products that are low on stock or nearing expiry."

    def handle(self, *args, **options):
        low_stock = Product.objects.filter(stock_quantity__lte=settings.LOW_STOCK_THRESHOLD, is_active=True)
        expiry_cutoff = timezone.now().date() + timedelta(days=settings.EXPIRY_ALERT_DAYS)
        expiring_soon = Product.objects.filter(
            expiry_date__isnull=False, expiry_date__lte=expiry_cutoff, is_active=True
        )

        self.stdout.write(self.style.WARNING(f"Low stock products: {low_stock.count()}"))
        for p in low_stock:
            self.stdout.write(f"  - {p.name} (qty: {p.stock_quantity})")

        self.stdout.write(self.style.WARNING(f"Products expiring within {settings.EXPIRY_ALERT_DAYS} days: {expiring_soon.count()}"))
        for p in expiring_soon:
            self.stdout.write(f"  - {p.name} (expires: {p.expiry_date})")

        self.stdout.write(self.style.SUCCESS("Alert check complete."))
