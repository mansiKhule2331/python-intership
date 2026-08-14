"""Read-only admin reporting endpoints."""
from drf_spectacular.utils import extend_schema
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions

from apps.common.permissions import IsAdmin
from .services import ReportService
from .serializers import (
    DailySalesItemSerializer, MonthlySalesItemSerializer, TopSellingProductSerializer,
    RevenueSummarySerializer, CustomerReportSerializer, InventoryReportSerializer,
)


class BaseReportView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdmin]


@extend_schema(tags=["Reports"], summary="Daily sales totals for the last N days (default 30)", responses=DailySalesItemSerializer(many=True))
class DailySalesReportView(BaseReportView):
    serializer_class = DailySalesItemSerializer
    def get(self, request):
        days = int(request.query_params.get("days", 30))
        return Response(list(ReportService.daily_sales(days)))


@extend_schema(tags=["Reports"], summary="Monthly sales totals for the last N months (default 12)", responses=MonthlySalesItemSerializer(many=True))
class MonthlySalesReportView(BaseReportView):
    serializer_class = MonthlySalesItemSerializer
    def get(self, request):
        months = int(request.query_params.get("months", 12))
        return Response(list(ReportService.monthly_sales(months)))


@extend_schema(tags=["Reports"], summary="Top-selling products by quantity sold", responses=TopSellingProductSerializer(many=True))
class TopSellingProductsReportView(BaseReportView):
    serializer_class = TopSellingProductSerializer
    def get(self, request):
        limit = int(request.query_params.get("limit", 10))
        return Response(list(ReportService.top_selling_products(limit)))


@extend_schema(tags=["Reports"], summary="Overall revenue, tax and discount summary", responses=RevenueSummarySerializer)
class RevenueReportView(BaseReportView):
    serializer_class = RevenueSummarySerializer
    def get(self, request):
        return Response(ReportService.revenue_summary())


@extend_schema(tags=["Reports"], summary="Customer engagement and top-spender report", responses=CustomerReportSerializer)
class CustomerReportView(BaseReportView):
    serializer_class = CustomerReportSerializer
    def get(self, request):
        return Response(ReportService.customer_report())


@extend_schema(tags=["Reports"], summary="Low-stock / out-of-stock inventory report", responses=InventoryReportSerializer)
class InventoryReportView(BaseReportView):
    serializer_class = InventoryReportSerializer
    def get(self, request):
        return Response(ReportService.inventory_report())
