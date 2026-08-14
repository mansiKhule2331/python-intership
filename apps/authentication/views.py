"""API views for authentication: registration, login, logout, profile, password management."""
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from rest_framework_simplejwt.views import TokenRefreshView as SimpleJWTTokenRefreshView

from .models import User
from .permissions import IsAdminForRegistration
from .serializers import (
    CustomerRegistrationSerializer, AdminRegistrationSerializer, LoginSerializer,
    UserProfileSerializer, ChangePasswordSerializer, ForgotPasswordSerializer,
    ResetPasswordSerializer, LogoutSerializer,
)
from .services import PasswordResetService


@extend_schema(tags=["Authentication"], summary="Register a new customer account")
class CustomerRegistrationView(generics.CreateAPIView):
    """POST /auth/register/customer/ — Public endpoint for customer sign-up."""
    queryset = User.objects.all()
    serializer_class = CustomerRegistrationSerializer
    permission_classes = [permissions.AllowAny]
    throttle_scope = "register"

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {"success": True, "message": "Customer registered successfully.",
             "data": UserProfileSerializer(user).data},
            status=status.HTTP_201_CREATED,
        )


@extend_schema(tags=["Authentication"], summary="Register a new admin account (admin-only)")
class AdminRegistrationView(generics.CreateAPIView):
    """POST /auth/register/admin/ — Only an existing admin can create another admin."""
    queryset = User.objects.all()
    serializer_class = AdminRegistrationSerializer
    permission_classes = [IsAdminForRegistration]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {"success": True, "message": "Admin registered successfully.",
             "data": UserProfileSerializer(user).data},
            status=status.HTTP_201_CREATED,
        )


@extend_schema(tags=["Authentication"], summary="Log in and receive JWT access/refresh tokens")
class LoginView(APIView):
    """POST /auth/login/ — email + password login."""
    permission_classes = [permissions.AllowAny]
    serializer_class = LoginSerializer
    throttle_scope = "login"

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        user = data["user"]
        return Response({
            "success": True,
            "message": "Login successful.",
            "data": {
                "access": data["access"],
                "refresh": data["refresh"],
                "user": UserProfileSerializer(user).data,
            },
        })


@extend_schema(tags=["Authentication"], summary="Log out by blacklisting the refresh token")
class LogoutView(APIView):
    """POST /auth/logout/ — blacklists the provided refresh token."""
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = LogoutSerializer

    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            token = RefreshToken(serializer.validated_data["refresh"])
            token.blacklist()
        except TokenError:
            return Response(
                {"success": False, "message": "Invalid or already blacklisted token."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response({"success": True, "message": "Logged out successfully."})


@extend_schema(tags=["Authentication"], summary="Refresh an access token")
class TokenRefreshView(SimpleJWTTokenRefreshView):
    """POST /auth/token/refresh/ — standard SimpleJWT refresh, kept here for schema grouping."""
    pass


@extend_schema(tags=["Authentication"], summary="Get or update the authenticated user's profile")
class ProfileView(generics.RetrieveUpdateAPIView):
    """GET/PUT/PATCH /auth/profile/ — the logged-in user's own profile."""
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


@extend_schema(tags=["Authentication"], summary="Change password (authenticated)")
class ChangePasswordView(APIView):
    """POST /auth/change-password/"""
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ChangePasswordSerializer

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        request.user.set_password(serializer.validated_data["new_password"])
        request.user.save(update_fields=["password"])
        return Response({"success": True, "message": "Password changed successfully."})


@extend_schema(tags=["Authentication"], summary="Request a password-reset OTP via email")
class ForgotPasswordView(APIView):
    """POST /auth/forgot-password/ — always returns a generic success message."""
    permission_classes = [permissions.AllowAny]
    serializer_class = ForgotPasswordSerializer
    throttle_scope = "password_reset"

    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        PasswordResetService.initiate_reset(serializer.validated_data["email"])
        return Response({
            "success": True,
            "message": "If an account with that email exists, a password reset OTP has been sent.",
        })


@extend_schema(tags=["Authentication"], summary="Reset password using the emailed OTP")
class ResetPasswordView(APIView):
    """POST /auth/reset-password/"""
    permission_classes = [permissions.AllowAny]
    serializer_class = ResetPasswordSerializer
    throttle_scope = "password_reset"

    def post(self, request):
        serializer = ResetPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        PasswordResetService.complete_reset(data["user"], data["otp_obj"], data["new_password"])
        return Response({"success": True, "message": "Password reset successfully."})
