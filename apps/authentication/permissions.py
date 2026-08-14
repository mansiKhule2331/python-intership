"""Authentication-app specific permissions."""
from rest_framework.permissions import BasePermission


class IsAdminForRegistration(BasePermission):
    """Only an authenticated admin may register another admin account."""
    message = "Only an existing admin can create new admin accounts."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "ADMIN")
