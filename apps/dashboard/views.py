"""Admin dashboard summary endpoint."""
from drf_spectacular.utils import extend_schema
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions

from apps.common.permissions import IsAdmin
from .services import DashboardService
from .serializers import DashboardSummarySerializer


@extend_schema(tags=["Dashboard"], responses=DashboardSummarySerializer,
               summary="Key store metrics at a glance (admin only)")
class DashboardSummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdmin]

    def get(self, request):
        data = DashboardService.get_summary()
        return Response(DashboardSummarySerializer(data).data)
