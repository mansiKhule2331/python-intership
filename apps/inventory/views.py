"""Views for the inventory app (admin only)."""
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404

from apps.common.permissions import IsAdmin
from apps.products.models import Product
from apps.products.serializers import ProductListSerializer
from .models import Inventory, InventoryLog
from .serializers import InventorySerializer, InventoryLogSerializer, StockUpdateSerializer
from .services import InventoryService


@extend_schema(tags=["Inventory"])
class InventoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only inventory snapshot + stock adjustment action. Admin only."""
    queryset = Inventory.objects.select_related("product").all()
    serializer_class = InventorySerializer
    permission_classes = [permissions.IsAuthenticated, IsAdmin]

    @extend_schema(request=StockUpdateSerializer, responses=InventorySerializer,
                   summary="Manually adjust stock for a product (restock or correction)")
    @action(detail=True, methods=["patch"], url_path="adjust-stock")
    def adjust_stock(self, request, pk=None):
        inventory = self.get_object()
        serializer = StockUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        InventoryService.adjust_stock(inventory.product, **serializer.validated_data)
        inventory.refresh_from_db()
        return Response(InventorySerializer(inventory).data)

    @extend_schema(summary="Full audit log of all stock changes")
    @action(detail=False, methods=["get"], url_path="history")
    def history(self, request):
        qs = InventoryLog.objects.select_related("product").all()
        page = self.paginate_queryset(qs)
        serializer = InventoryLogSerializer(page or qs, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else Response(serializer.data)

    @extend_schema(summary="Products at or below the low-stock threshold")
    @action(detail=False, methods=["get"], url_path="low-stock-report")
    def low_stock_report(self, request):
        qs = InventoryService.low_stock_report()
        page = self.paginate_queryset(qs)
        serializer = ProductListSerializer(page or qs, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else Response(serializer.data)

    @extend_schema(summary="Products that are completely out of stock")
    @action(detail=False, methods=["get"], url_path="out-of-stock-report")
    def out_of_stock_report(self, request):
        qs = InventoryService.out_of_stock_report()
        page = self.paginate_queryset(qs)
        serializer = ProductListSerializer(page or qs, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else Response(serializer.data)
