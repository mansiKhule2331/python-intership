"""URL routes for the cart app."""
from django.urls import path
from . import views

app_name = "cart"

urlpatterns = [
    path("", views.CartDetailView.as_view(), name="cart-detail"),
    path("add/", views.CartAddItemView.as_view(), name="cart-add"),
    path("items/<uuid:item_id>/", views.CartUpdateItemView.as_view(), name="cart-item-update"),
    path("items/<uuid:item_id>/remove/", views.CartRemoveItemView.as_view(), name="cart-item-remove"),
    path("clear/", views.CartClearView.as_view(), name="cart-clear"),
]
