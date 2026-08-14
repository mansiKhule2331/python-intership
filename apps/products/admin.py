from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "brand", "price", "stock_quantity", "expiry_date", "is_active")
    list_filter = ("category", "brand", "is_active")
    search_fields = ("name", "barcode", "brand")
