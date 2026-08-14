"""Filtering support for categories."""
import django_filters
from .models import Category


class CategoryFilter(django_filters.FilterSet):
    parent = django_filters.UUIDFilter(field_name="parent__id")
    is_active = django_filters.BooleanFilter()

    class Meta:
        model = Category
        fields = ["parent", "is_active"]
