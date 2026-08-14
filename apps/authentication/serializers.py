"""Serializers for authentication: registration, login, profile, password flows."""
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.utils import timezone
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User, PasswordResetOTP


class CustomerRegistrationSerializer(serializers.ModelSerializer):
    """Registers a new customer account."""
    password = serializers.CharField(write_only=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "confirm_password",
                  "first_name", "last_name", "phone_number", "address"]
        read_only_fields = ["id"]

    def validate(self, attrs):
        if attrs["password"] != attrs.pop("confirm_password"):
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        validated_data["role"] = User.Role.CUSTOMER
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class AdminRegistrationSerializer(serializers.ModelSerializer):
    """
    Registers a new admin account.
    Exposed endpoint is protected by IsAdmin permission — only an existing
    admin can create another admin (bootstrap admin is created via createsuperuser).
    """
    password = serializers.CharField(write_only=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "confirm_password",
                  "first_name", "last_name", "phone_number"]
        read_only_fields = ["id"]

    def validate(self, attrs):
        if attrs["password"] != attrs.pop("confirm_password"):
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        validated_data["role"] = User.Role.ADMIN
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.is_staff = True
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    """Authenticates a user by email + password and issues JWT tokens."""
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(email=attrs["email"], password=attrs["password"])
        if not user:
            raise serializers.ValidationError("Invalid email or password.")
        if not user.is_active:
            raise serializers.ValidationError("This account has been deactivated.")

        refresh = RefreshToken.for_user(user)
        return {
            "user": user,
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    """Read/update the authenticated user's own profile."""

    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name",
                  "phone_number", "address", "role", "profile_picture",
                  "is_verified", "created_at"]
        read_only_fields = ["id", "email", "role", "is_verified", "created_at"]


class ChangePasswordSerializer(serializers.Serializer):
    """Changes password for an already-authenticated user."""
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, validators=[validate_password])

    def validate_old_password(self, value):
        user = self.context["request"].user
        if not user.check_password(value):
            raise serializers.ValidationError("Old password is incorrect.")
        return value


class ForgotPasswordSerializer(serializers.Serializer):
    """Initiates the forgot-password flow: generates & emails an OTP."""
    email = serializers.EmailField()

    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            # Do not reveal whether the email exists — respond generically at view level.
            pass
        return value


class ResetPasswordSerializer(serializers.Serializer):
    """Resets password given a valid OTP."""
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)
    new_password = serializers.CharField(write_only=True, validators=[validate_password])

    def validate(self, attrs):
        try:
            user = User.objects.get(email=attrs["email"])
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid email or OTP.")

        otp_obj = PasswordResetOTP.objects.filter(
            user=user, otp=attrs["otp"], is_used=False
        ).order_by("-created_at").first()

        if not otp_obj or otp_obj.expires_at < timezone.now():
            raise serializers.ValidationError("Invalid or expired OTP.")

        attrs["user"] = user
        attrs["otp_obj"] = otp_obj
        return attrs


class LogoutSerializer(serializers.Serializer):
    """Blacklists a refresh token on logout."""
    refresh = serializers.CharField()
