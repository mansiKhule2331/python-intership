"""Staff-app models — delivery assignments live here; the staff *accounts* are User rows
with role=DELIVERY_STAFF, managed through this app's endpoints."""
from django.db import models
from django.conf import settings
from apps.common.models import BaseModel


class DeliveryAssignment(BaseModel):
    """Tracks which delivery staff member is handling which order, and its delivery outcome."""
    order = models.OneToOneField("orders.Order", on_delete=models.CASCADE, related_name="delivery_assignment")
    delivery_staff = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="assignments",
        limit_choices_to={"role": "DELIVERY_STAFF"},
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    remarks = models.TextField(blank=True)

    class Meta:
        db_table = "delivery_assignments"

    def __str__(self):
        return f"{self.order.order_number} -> {self.delivery_staff.email}"
