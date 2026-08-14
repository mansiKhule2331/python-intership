"""Category model — supports nested (parent/child) categories."""
from django.db import models
from apps.common.models import SoftDeleteModel


class Category(SoftDeleteModel):
    """A product category, optionally nested under a parent category."""
    name = models.CharField(max_length=150, unique=True, db_index=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="categories/", null=True, blank=True)
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, related_name="subcategories"
    )
    slug = models.SlugField(max_length=170, unique=True, db_index=True)

    class Meta:
        db_table = "categories"
        verbose_name_plural = "Categories"
        ordering = ["name"]
        indexes = [models.Index(fields=["slug", "is_active"])]

    def __str__(self):
        return self.name if not self.parent else f"{self.parent.name} > {self.name}"
