"""Views for the staff app: manage staff accounts, roles, and delivery assignments."""
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters as drf_filters

from apps.authentication.models import User
from apps.authentication.filters import UserFilter
from apps.common.permissions import IsAdmin
from .models import DeliveryAssignment
from .serializers import StaffSerializer, StaffCreateSerializer, DeliveryAssignmentSerializer


@extend_schema(tags=["Staff"])
class StaffViewSet(viewsets.ModelViewSet):
    """Admin-only CRUD over Admin & Delivery Staff accounts."""
    queryset = User.objects.filter(role__in=[User.Role.ADMIN, User.Role.DELIVERY_STAFF])
    permission_classes = [permissions.IsAuthenticated, IsAdmin]
    filter_backends = [DjangoFilterBackend, drf_filters.SearchFilter]
    filterset_class = UserFilter
    search_fields = ["username", "email", "phone_number"]

    def get_serializer_class(self):
        return StaffCreateSerializer if self.action == "create" else StaffSerializer


@extend_schema(tags=["Staff"])
class DeliveryAssignmentViewSet(viewsets.ModelViewSet):
    """Admin-only management of which delivery staff handles which order."""
    queryset = DeliveryAssignment.objects.select_related("order", "delivery_staff").all()
    serializer_class = DeliveryAssignmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdmin]
