"""Order-app specific permissions."""
from rest_framework.permissions import BasePermission


class IsOrderOwnerOrAdmin(BasePermission):
    """Customers may only access their own orders; admins can access all."""
    message = "You can only access your own orders."

    def has_object_permission(self, request, view, obj):
        return bool(request.user.role == "ADMIN" or obj.customer_id == request.user.id)
