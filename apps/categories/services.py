"""Business logic for categories (kept thin; CRUD lives mostly in the serializer)."""
from .models import Category


class CategoryService:
    @staticmethod
    def get_active_tree():
        """Returns all active top-level categories with their active subcategories prefetched."""
        return Category.objects.filter(parent__isnull=True, is_active=True).prefetch_related("subcategories")
