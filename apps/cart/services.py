"""Business logic for cart operations — kept separate from views for reuse/testability."""
from rest_framework.exceptions import ValidationError
from .models import Cart, CartItem
from apps.products.models import Product


class CartService:
    @staticmethod
    def get_or_create_cart(user) -> Cart:
        cart, _ = Cart.objects.get_or_create(customer=user)
        return cart

    @staticmethod
    def add_item(cart: Cart, product: Product, quantity: int) -> CartItem:
        if quantity < 1:
            raise ValidationError("Quantity must be at least 1.")
        if quantity > product.stock_quantity:
            raise ValidationError(f"Only {product.stock_quantity} unit(s) of '{product.name}' are in stock.")

        item, created = CartItem.objects.get_or_create(cart=cart, product=product, defaults={"quantity": quantity})
        if not created:
            new_qty = item.quantity + quantity
            if new_qty > product.stock_quantity:
                raise ValidationError(f"Only {product.stock_quantity} unit(s) of '{product.name}' are in stock.")
            item.quantity = new_qty
            item.save(update_fields=["quantity", "updated_at"])
        return item

    @staticmethod
    def update_quantity(item: CartItem, quantity: int) -> CartItem:
        if quantity < 1:
            raise ValidationError("Quantity must be at least 1.")
        if quantity > item.product.stock_quantity:
            raise ValidationError(f"Only {item.product.stock_quantity} unit(s) available.")
        item.quantity = quantity
        item.save(update_fields=["quantity", "updated_at"])
        return item

    @staticmethod
    def clear_cart(cart: Cart) -> None:
        cart.items.all().delete()
