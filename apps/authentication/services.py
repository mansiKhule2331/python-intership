"""Business-logic layer for authentication: OTP generation and email dispatch."""
from datetime import timedelta
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

from apps.common.utils import generate_otp
from .models import PasswordResetOTP, User


class PasswordResetService:
    """Encapsulates the forgot/reset password business logic."""

    OTP_VALIDITY_MINUTES = 10

    @staticmethod
    def initiate_reset(email: str) -> None:
        """Creates an OTP (if the user exists) and emails it. Silent no-op otherwise."""
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return

        otp = generate_otp()
        PasswordResetOTP.objects.create(
            user=user,
            otp=otp,
            expires_at=timezone.now() + timedelta(minutes=PasswordResetService.OTP_VALIDITY_MINUTES),
        )

        send_mail(
            subject="Grocery Store — Password Reset OTP",
            message=(
                f"Hello {user.first_name or user.username},\n\n"
                f"Your password reset OTP is: {otp}\n"
                f"It is valid for {PasswordResetService.OTP_VALIDITY_MINUTES} minutes.\n\n"
                "If you did not request this, please ignore this email."
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=True,
        )

    @staticmethod
    def complete_reset(user: User, otp_obj: PasswordResetOTP, new_password: str) -> None:
        """Sets the new password and marks the OTP as used."""
        user.set_password(new_password)
        user.save(update_fields=["password"])
        otp_obj.is_used = True
        otp_obj.save(update_fields=["is_used"])
