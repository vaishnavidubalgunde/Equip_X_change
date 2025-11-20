from django.db.models import Q
from rest_framework import permissions, status, viewsets
from rest_framework.response import Response

from payments.services import create_payment_intent
from sustainability.service import create_impact_for_booking

from .models import Booking, Review
from .serializers import BookingSerializer, ReviewSerializer


class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Booking.objects.filter(
            Q(renter=user) | Q(listing__owner=user)
        ).select_related("listing", "listing__owner")

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        booking = serializer.save(renter=request.user)

        # sustainability impact
        create_impact_for_booking(booking)

        # Stripe PaymentIntent
        payment_data = create_payment_intent(booking)
        booking.stripe_intent_id = payment_data["id"]
        booking.status = Booking.Status.PENDING
        booking.save(update_fields=["stripe_intent_id", "status"])

        output = self.get_serializer(booking).data
        output["stripe_client_secret"] = payment_data["client_secret"]
        headers = self.get_success_headers(output)
        return Response(output, status=status.HTTP_201_CREATED, headers=headers)


class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Review.objects.filter(Q(from_user=user) | Q(to_user=user))

    def perform_create(self, serializer):
        serializer.save(from_user=self.request.user)
