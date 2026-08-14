"""Django admin registration for authentication models."""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User, PasswordResetOTP


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    model = User
    list_display = ("email", "username", "role", "is_verified", "is_active", "created_at")
    list_filter = ("role", "is_active", "is_verified")
    search_fields = ("email", "username", "phone_number")
    ordering = ("-created_at",)
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("Grocery Store Profile", {"fields": ("role", "phone_number", "address", "profile_picture", "is_verified")}),
    )


@admin.register(PasswordResetOTP)
class PasswordResetOTPAdmin(admin.ModelAdmin):
    list_display = ("user", "otp", "is_used", "created_at", "expires_at")
    list_filter = ("is_used",)
