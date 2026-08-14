"""Custom User model with role-based access control."""
import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models
from apps.common.validators import validate_phone_number


class User(AbstractUser):
    """
    Custom user model. Extends Django's AbstractUser with a UUID pk,
    a `role` field driving RBAC, and grocery-store specific profile fields.
    """

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        CUSTOMER = "CUSTOMER", "Customer"
        DELIVERY_STAFF = "DELIVERY_STAFF", "Delivery Staff"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, db_index=True)
    phone_number = models.CharField(max_length=15, blank=True, validators=[validate_phone_number])
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER, db_index=True)
    address = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile_pictures/", null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    class Meta:
        db_table = "auth_user"
        indexes = [models.Index(fields=["email", "role"])]

    def __str__(self):
        return f"{self.email} ({self.role})"

    @property
    def is_admin(self) -> bool:
        return self.role == self.Role.ADMIN

    @property
    def is_customer(self) -> bool:
        return self.role == self.Role.CUSTOMER

    @property
    def is_delivery_staff(self) -> bool:
        return self.role == self.Role.DELIVERY_STAFF


class PasswordResetOTP(models.Model):
    """Stores a one-time password used for the forgot-password flow."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reset_otps")
    otp = models.CharField(max_length=6)
    is_used = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    class Meta:
        db_table = "password_reset_otp"
        ordering = ["-created_at"]

    def __str__(self):
        return f"OTP for {self.user.email}"
