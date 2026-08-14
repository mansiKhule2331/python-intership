from django.contrib import admin
from .models import DeliveryAssignment


@admin.register(DeliveryAssignment)
class DeliveryAssignmentAdmin(admin.ModelAdmin):
    list_display = ("order", "delivery_staff", "assigned_at", "delivered_at")
