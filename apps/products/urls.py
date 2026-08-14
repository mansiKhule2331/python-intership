"""URL routes for the products app."""
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet

router = DefaultRouter()
router.register("", ProductViewSet, basename="product")

app_name = "products"
urlpatterns = router.urls
