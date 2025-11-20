from django.db.models import Sum
from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import ImpactRecord


class ImpactSummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user

        global_agg = ImpactRecord.objects.aggregate(
            total_co2_saved=Sum("co2_saved"),
            total_water_saved=Sum("water_saved"),
            total_metal_saved=Sum("metal_saved"),
        )

        user_agg = ImpactRecord.objects.filter(
            booking__renter=user
        ).aggregate(
            total_co2_saved=Sum("co2_saved"),
            total_water_saved=Sum("water_saved"),
            total_metal_saved=Sum("metal_saved"),
        )

        return Response(
            {
                "global": global_agg,
                "user": user_agg,
            }
        )
