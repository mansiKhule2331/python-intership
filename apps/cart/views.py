"""Views for the cart app — one cart per authenticated customer."""
from drf_spectacular.utils import extend_schema
from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import get_object_or_404

from apps.common.permissions import IsCustomer
from .models import CartItem
from .serializers import CartSerializer, CartItemSerializer
from .services import CartService
from apps.products.models import Product


@extend_schema(tags=["Cart"], summary="View the authenticated customer's cart")
class CartDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCustomer]
    serializer_class = CartSerializer

    def get(self, request):
        cart = CartService.get_or_create_cart(request.user)
        return Response(CartSerializer(cart).data)


@extend_schema(tags=["Cart"], summary="Add a product to the cart")
class CartAddItemView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCustomer]
    serializer_class = CartItemSerializer

    def post(self, request):
        product_id = request.data.get("product")
        quantity = int(request.data.get("quantity", 1))
        product = get_object_or_404(Product, pk=product_id, is_active=True)
        cart = CartService.get_or_create_cart(request.user)
        item = CartService.add_item(cart, product, quantity)
        return Response(CartItemSerializer(item).data, status=status.HTTP_201_CREATED)


@extend_schema(tags=["Cart"], summary="Update quantity of a cart item")
class CartUpdateItemView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCustomer]
    serializer_class = CartItemSerializer

    def patch(self, request, item_id):
        cart = CartService.get_or_create_cart(request.user)
        item = get_object_or_404(CartItem, pk=item_id, cart=cart)
        quantity = int(request.data.get("quantity"))
        item = CartService.update_quantity(item, quantity)
        return Response(CartItemSerializer(item).data)


@extend_schema(tags=["Cart"], summary="Remove a single item from the cart")
class CartRemoveItemView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCustomer]
    serializer_class = CartItemSerializer

    def delete(self, request, item_id):
        cart = CartService.get_or_create_cart(request.user)
        item = get_object_or_404(CartItem, pk=item_id, cart=cart)
        item.delete()
        return Response({"success": True, "message": "Item removed from cart."}, status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=["Cart"], summary="Clear the entire cart")
class CartClearView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCustomer]
    serializer_class = CartSerializer

    def delete(self, request):
        cart = CartService.get_or_create_cart(request.user)
        CartService.clear_cart(cart)
        return Response({"success": True, "message": "Cart cleared."}, status=status.HTTP_204_NO_CONTENT)
