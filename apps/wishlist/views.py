"""Views for the wishlist app."""
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, permissions, mixins
from apps.common.permissions import IsCustomer
from .models import WishlistItem
from .serializers import WishlistItemSerializer


@extend_schema(tags=["Wishlist"])
class WishlistViewSet(mixins.ListModelMixin, mixins.CreateModelMixin,
                       mixins.DestroyModelMixin, viewsets.GenericViewSet):
    """List / add / remove wishlist items for the authenticated customer."""
    serializer_class = WishlistItemSerializer
    permission_classes = [permissions.IsAuthenticated, IsCustomer]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False) or not self.request.user.is_authenticated:
            return WishlistItem.objects.none()
        return WishlistItem.objects.filter(customer=self.request.user).select_related("product")

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
