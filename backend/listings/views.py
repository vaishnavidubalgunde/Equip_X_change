from django.db.models import Q
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response

from .models import Listing, ListingImage
from .serializers import ListingImageSerializer, ListingSerializer


class ListingViewSet(viewsets.ModelViewSet):
    serializer_class = ListingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = (
            Listing.objects.filter(is_active=True)
            .select_related("owner", "micro_hub")
            .prefetch_related("images")
        )
        params = self.request.query_params
        category = params.get("category")
        location = params.get("location")
        min_price = params.get("min_price")
        max_price = params.get("max_price")

        if category:
            qs = qs.filter(category=category)
        if location:
            qs = qs.filter(Q(location_text__icontains=location))
        if min_price:
            qs = qs.filter(price_per_day__gte=min_price)
        if max_price:
            qs = qs.filter(price_per_day__lte=max_price)

        return qs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(
        detail=True,
        methods=["post"],
        url_path="upload-image",
        parser_classes=[MultiPartParser],
    )
    def upload_image(self, request, pk=None):
        listing = self.get_object()
        image = request.FILES.get("image")
        if not image:
            return Response(
                {"detail": "No image uploaded."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if image.size > 5 * 1024 * 1024:
            return Response(
                {"detail": "Image too large (max 5MB)."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        listing_image = ListingImage.objects.create(listing=listing, image=image)
        serializer = ListingImageSerializer(listing_image)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
