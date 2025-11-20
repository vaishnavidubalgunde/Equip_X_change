from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from listings.models import Listing

from .ledger import append_block, find_block_by_hash
from .serializers import CertificateSerializer, GenerateCertificateSerializer


class GenerateCertificateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = GenerateCertificateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        listing_id = serializer.validated_data["listing_id"]

        try:
            listing = Listing.objects.get(id=listing_id, owner=request.user)
        except Listing.DoesNotExist:
            return Response(
                {"detail": "Listing not found or not owned by user."},
                status=status.HTTP_404_NOT_FOUND,
            )

        snapshot = {
            "listing_id": listing.id,
            "owner_id": listing.owner_id,
            "title": listing.title,
            "description": listing.description,
            "category": listing.category,
            "price_per_day": str(listing.price_per_day),
            "images": [img.image.name for img in listing.images.all()],
        }

        block = append_block(snapshot)
        listing.blockchain_hash = block["hash"]
        listing.save(update_fields=["blockchain_hash"])

        response_serializer = CertificateSerializer(block)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)


class VerifyCertificateView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, hash: str, *args, **kwargs):  # type: ignore[override]
        block = find_block_by_hash(hash)
        if not block:
            return Response(
                {"valid": False, "detail": "Certificate not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = CertificateSerializer(block)
        return Response({"valid": True, "certificate": serializer.data})
