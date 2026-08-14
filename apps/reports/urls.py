from django.urls import path
from . import views

app_name = "reports"

urlpatterns = [
    path("sales/daily/", views.DailySalesReportView.as_view(), name="daily-sales"),
    path("sales/monthly/", views.MonthlySalesReportView.as_view(), name="monthly-sales"),
    path("products/top-selling/", views.TopSellingProductsReportView.as_view(), name="top-selling-products"),
    path("revenue/", views.RevenueReportView.as_view(), name="revenue"),
    path("customers/", views.CustomerReportView.as_view(), name="customers"),
    path("inventory/", views.InventoryReportView.as_view(), name="inventory"),
]
