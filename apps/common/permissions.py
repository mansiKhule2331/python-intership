"""Shared, reusable DRF permission classes based on the User.role field."""
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdmin(BasePermission):
    """Allows access only to users with the ADMIN role."""
    message = "Only administrators are allowed to perform this action."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "ADMIN")


class IsCustomer(BasePermission):
    """Allows access only to users with the CUSTOMER role."""
    message = "Only customers are allowed to perform this action."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "CUSTOMER")


class IsDeliveryStaff(BasePermission):
    """Allows access only to users with the DELIVERY_STAFF role."""
    message = "Only delivery staff are allowed to perform this action."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "DELIVERY_STAFF")


class IsAdminOrReadOnly(BasePermission):
    """Everyone (authenticated) can read; only admins can write."""
    message = "Only administrators can modify this resource."

    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        if request.method in SAFE_METHODS:
            return True
        return request.user.role == "ADMIN"


class IsOwnerOrAdmin(BasePermission):
    """Object-level permission: owner of the object or an admin may access it."""
    message = "You do not have permission to access this resource."

    def has_object_permission(self, request, view, obj):
        owner = getattr(obj, "customer", None) or getattr(obj, "user", None)
        return bool(request.user.role == "ADMIN" or owner == request.user)
