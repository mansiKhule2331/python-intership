"""Signal handlers for the authentication app."""
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User


@receiver(post_save, sender=User)
def log_new_user(sender, instance, created, **kwargs):
    """Placeholder hook — e.g. could trigger a welcome email or analytics event."""
    if created:
        # Intentionally lightweight; extend here for welcome emails, audit logs, etc.
        pass
