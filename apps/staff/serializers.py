from rest_framework import serializers
from apps.authentication.models import User
from apps.authentication.serializers import AdminRegistrationSerializer
from .models import DeliveryAssignment


class StaffSerializer(serializers.ModelSerializer):
    """CRUD serializer for staff accounts (Admin & Delivery Staff roles)."""

    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "phone_number",
                  "role", "is_active", "created_at"]
        read_only_fields = ["id", "created_at"]


class StaffCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    role = serializers.ChoiceField(choices=[User.Role.ADMIN, User.Role.DELIVERY_STAFF])

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "first_name", "last_name", "phone_number", "role"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        if user.role == User.Role.ADMIN:
            user.is_staff = True
        user.save()
        return user


class DeliveryAssignmentSerializer(serializers.ModelSerializer):
    order_number = serializers.CharField(source="order.order_number", read_only=True)
    delivery_staff_email = serializers.CharField(source="delivery_staff.email", read_only=True)

    class Meta:
        model = DeliveryAssignment
        fields = ["id", "order", "order_number", "delivery_staff", "delivery_staff_email",
                  "assigned_at", "delivered_at", "remarks"]
        read_only_fields = ["id", "assigned_at"]
