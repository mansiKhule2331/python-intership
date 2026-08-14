from rest_framework import serializers
from .models import WishlistItem


class WishlistItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    product_price = serializers.DecimalField(source="product.price", max_digits=10, decimal_places=2, read_only=True)
    product_image = serializers.ImageField(source="product.image", read_only=True)

    class Meta:
        model = WishlistItem
        fields = ["id", "product", "product_name", "product_price", "product_image", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_product(self, value):
        request = self.context["request"]
        if WishlistItem.objects.filter(customer=request.user, product=value).exists():
            raise serializers.ValidationError("This product is already in your wishlist.")
        return value
