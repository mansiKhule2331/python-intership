from rest_framework.routers import DefaultRouter
from .views import InventoryViewSet

router = DefaultRouter()
router.register("", InventoryViewSet, basename="inventory")

app_name = "inventory"
urlpatterns = router.urls
