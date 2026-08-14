"""Views for the products (grocery items) app."""
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Product
from .serializers import ProductSerializer, ProductListSerializer
from .filters import ProductFilter
from .permissions import IsAdminOrReadOnly
from .services import ProductService


@extend_schema(tags=["Products"])
class ProductViewSet(viewsets.ModelViewSet):
    """
    Full CRUD for grocery items.
    - Admins: create / update / delete
    - Customers: read-only (list / retrieve), plus low-stock & expiry-alert views for staff use.
    """
    queryset = Product.objects.select_related("category").filter(is_active=True)
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ["name", "brand", "barcode", "description"]
    ordering_fields = ["price", "stock_quantity", "created_at", "name", "expiry_date"]

    def get_serializer_class(self):
        return ProductListSerializer if self.action == "list" else ProductSerializer

    @extend_schema(summary="List products with stock at or below the configured low-stock threshold")
    @action(detail=False, methods=["get"], url_path="low-stock")
    def low_stock(self, request):
        qs = ProductService.low_stock_products()
        page = self.paginate_queryset(qs)
        serializer = ProductListSerializer(page or qs, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else Response(serializer.data)

    @extend_schema(summary="List products nearing their expiry date")
    @action(detail=False, methods=["get"], url_path="expiring-soon")
    def expiring_soon(self, request):
        qs = ProductService.expiring_soon_products()
        page = self.paginate_queryset(qs)
        serializer = ProductListSerializer(page or qs, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else Response(serializer.data)

    @extend_schema(summary="List products that are completely out of stock")
    @action(detail=False, methods=["get"], url_path="out-of-stock")
    def out_of_stock(self, request):
        qs = ProductService.out_of_stock_products()
        page = self.paginate_queryset(qs)
        serializer = ProductListSerializer(page or qs, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else Response(serializer.data)
