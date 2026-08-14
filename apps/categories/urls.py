"""URL routes for the categories app."""
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet

router = DefaultRouter()
router.register("", CategoryViewSet, basename="category")

app_name = "categories"
urlpatterns = router.urls
