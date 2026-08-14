"""Business logic layer for order placement and status transitions."""
from django.conf import settings
from django.db import transaction
from rest_framework.exceptions import ValidationError

from apps.common.utils import generate_order_number
from apps.cart.models import Cart
from .models import Order, OrderItem, OrderStatusHistory

# Valid forward transitions for order status
VALID_TRANSITIONS = {
    Order.OrderStatus.PENDING: {Order.OrderStatus.CONFIRMED, Order.OrderStatus.CANCELLED},
    Order.OrderStatus.CONFIRMED: {Order.OrderStatus.PACKED, Order.OrderStatus.CANCELLED},
    Order.OrderStatus.PACKED: {Order.OrderStatus.DISPATCHED, Order.OrderStatus.CANCELLED},
    Order.OrderStatus.DISPATCHED: {Order.OrderStatus.DELIVERED},
    Order.OrderStatus.DELIVERED: set(),
    Order.OrderStatus.CANCELLED: set(),
}


class OrderService:
    @staticmethod
    @transaction.atomic
    def place_order_from_cart(customer, cart: Cart, address: str, phone: str, notes: str = "") -> Order:
        """Creates an Order + OrderItems from the customer's cart, deducts stock, and clears the cart."""
        items = list(cart.items.select_related("product").select_for_update(of=("product",)))
        if not items:
            raise ValidationError("Cannot place an order with an empty cart.")

        subtotal = 0
        discount_total = 0
        order = Order.objects.create(
            order_number=generate_order_number(),
            customer=customer,
            address=address,
            phone=phone,
            notes=notes,
        )

        for cart_item in items:
            product = cart_item.product
            if cart_item.quantity > product.stock_quantity:
                raise ValidationError(f"Insufficient stock for '{product.name}'.")

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=cart_item.quantity,
                unit_price=product.price,
                discount=product.discount,
            )
            line_subtotal = float(product.price) * cart_item.quantity
            line_discount = line_subtotal * float(product.discount) / 100
            subtotal += line_subtotal
            discount_total += line_discount

            product.stock_quantity -= cart_item.quantity
            product.save(update_fields=["stock_quantity", "updated_at"])

            OrderService._log_inventory_change(product, -cart_item.quantity, reason=f"Order {order.order_number}")

        tax = (subtotal - discount_total) * (settings.DEFAULT_TAX_PERCENT / 100)
        order.subtotal_amount = round(subtotal, 2)
        order.discount_amount = round(discount_total, 2)
        order.tax_amount = round(tax, 2)
        order.total_amount = round(subtotal - discount_total + tax, 2)
        order.save()

        OrderStatusHistory.objects.create(order=order, status=Order.OrderStatus.PENDING, changed_by=customer)
        cart.items.all().delete()
        return order

    @staticmethod
    def _log_inventory_change(product, delta, reason=""):
        from apps.inventory.models import InventoryLog
        InventoryLog.objects.create(product=product, change=delta, reason=reason)

    @staticmethod
    @transaction.atomic
    def update_status(order: Order, new_status: str, changed_by, note: str = "") -> Order:
        current = order.order_status
        if new_status == current:
            return order
        allowed = VALID_TRANSITIONS.get(current, set())
        if new_status not in allowed:
            raise ValidationError(f"Cannot transition order from '{current}' to '{new_status}'.")

        if new_status == Order.OrderStatus.CANCELLED:
            # restock items on cancellation
            for item in order.items.select_related("product"):
                item.product.stock_quantity += item.quantity
                item.product.save(update_fields=["stock_quantity", "updated_at"])
                OrderService._log_inventory_change(item.product, item.quantity, reason=f"Cancelled {order.order_number}")

        order.order_status = new_status
        order.save(update_fields=["order_status", "updated_at"])
        OrderStatusHistory.objects.create(order=order, status=new_status, changed_by=changed_by, note=note)
        return order
