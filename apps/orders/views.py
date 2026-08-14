"""Views for the orders app."""
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters as drf_filters

from apps.common.permissions import IsCustomer, IsAdmin
from apps.cart.services import CartService
from .models import Order
from .serializers import (
    OrderSerializer, PlaceOrderSerializer, UpdateOrderStatusSerializer, AssignDeliveryStaffSerializer,
)
from .services import OrderService
from .filters import OrderFilter
from .permissions import IsOrderOwnerOrAdmin


@extend_schema(tags=["Orders"])
class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    """
    - Customers: see only their own orders, and can place new orders / cancel.
    - Admins: see all orders, update status, assign delivery staff.
    """
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated, IsOrderOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, drf_filters.OrderingFilter]
    filterset_class = OrderFilter
    ordering_fields = ["created_at", "total_amount"]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False) or not self.request.user.is_authenticated:
            return Order.objects.none()
        qs = Order.objects.select_related("customer", "delivery_staff").prefetch_related("items", "status_history")
        if self.request.user.role == "ADMIN":
            return qs
        return qs.filter(customer=self.request.user)

    @extend_schema(
        tags=["Orders"], request=PlaceOrderSerializer, responses=OrderSerializer,
        summary="Place an order from the current cart",
    )
    @action(detail=False, methods=["post"], permission_classes=[permissions.IsAuthenticated, IsCustomer])
    def place(self, request):
        serializer = PlaceOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cart = CartService.get_or_create_cart(request.user)
        order = OrderService.place_order_from_cart(request.user, cart, **serializer.validated_data)
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)

    @extend_schema(
        tags=["Orders"], request=UpdateOrderStatusSerializer, responses=OrderSerializer,
        summary="Update an order's status (admin only)",
    )
    @action(detail=True, methods=["patch"], url_path="status", permission_classes=[permissions.IsAuthenticated, IsAdmin])
    def update_status(self, request, pk=None):
        order = self.get_object()
        serializer = UpdateOrderStatusSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = OrderService.update_status(
            order, serializer.validated_data["order_status"], request.user, serializer.validated_data.get("note", "")
        )
        return Response(OrderSerializer(order).data)

    @extend_schema(
        tags=["Orders"], request=AssignDeliveryStaffSerializer, responses=OrderSerializer,
        summary="Assign a delivery staff member to an order (admin only)",
    )
    @action(detail=True, methods=["patch"], url_path="assign-delivery",
            permission_classes=[permissions.IsAuthenticated, IsAdmin])
    def assign_delivery(self, request, pk=None):
        from apps.authentication.models import User
        order = self.get_object()
        serializer = AssignDeliveryStaffSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        staff = User.objects.get(pk=serializer.validated_data["delivery_staff"], role="DELIVERY_STAFF")
        order.delivery_staff = staff
        order.save(update_fields=["delivery_staff", "updated_at"])
        return Response(OrderSerializer(order).data)

    @extend_schema(tags=["Orders"], summary="Cancel one's own pending/confirmed order")
    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated, IsCustomer])
    def cancel(self, request, pk=None):
        order = self.get_object()
        order = OrderService.update_status(order, Order.OrderStatus.CANCELLED, request.user, "Cancelled by customer")
        return Response(OrderSerializer(order).data)
