"""Reusable abstract base models shared across the whole project."""
import uuid
from django.db import models


class BaseModel(models.Model):
    """
    Abstract base model providing a UUID primary key and audit timestamps.
    All domain models should inherit from this to stay consistent.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ["-created_at"]


class SoftDeleteModel(BaseModel):
    """Abstract model adding soft-delete support (is_active flag) instead of hard deletes."""
    is_active = models.BooleanField(default=True, db_index=True)

    class Meta:
        abstract = True

    def soft_delete(self):
        self.is_active = False
        self.save(update_fields=["is_active"])
