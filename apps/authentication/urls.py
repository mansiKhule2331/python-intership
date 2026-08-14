"""URL routes for the authentication app."""
from django.urls import path
from . import views

app_name = "authentication"

urlpatterns = [
    path("register/customer/", views.CustomerRegistrationView.as_view(), name="register-customer"),
    path("register/admin/", views.AdminRegistrationView.as_view(), name="register-admin"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("token/refresh/", views.TokenRefreshView.as_view(), name="token-refresh"),
    path("profile/", views.ProfileView.as_view(), name="profile"),
    path("change-password/", views.ChangePasswordView.as_view(), name="change-password"),
    path("forgot-password/", views.ForgotPasswordView.as_view(), name="forgot-password"),
    path("reset-password/", views.ResetPasswordView.as_view(), name="reset-password"),
]
