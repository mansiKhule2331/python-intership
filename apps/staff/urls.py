from rest_framework.routers import DefaultRouter
from .views import StaffViewSet, DeliveryAssignmentViewSet

router = DefaultRouter()
router.register("assignments", DeliveryAssignmentViewSet, basename="delivery-assignment")
router.register("", StaffViewSet, basename="staff")

app_name = "staff"
urlpatterns = router.urls
