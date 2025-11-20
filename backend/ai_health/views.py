from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from listings.models import Listing

from .serializers import PredictRequestSerializer, PredictResponseSerializer
from .service import predict_equipment_health


class PredictHealthView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = PredictRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        listing_id = serializer.validated_data["listing_id"]

        try:
            listing = Listing.objects.get(id=listing_id, owner=request.user)
        except Listing.DoesNotExist:
            return Response(
                {"detail": "Listing not found or not owned by user."},
                status=status.HTTP_404_NOT_FOUND,
            )

        result = predict_equipment_health(listing)
        listing.condition_report = result
        listing.save(update_fields=["condition_report"])

        response_serializer = PredictResponseSerializer(result)
        return Response(response_serializer.data)
