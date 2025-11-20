import stripe
from django.conf import settings
from django.http import HttpResponse
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from bookings.models import Booking


class StripeWebhookView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        payload = request.body
        sig_header = request.META.get("HTTP_STRIPE_SIGNATURE", "")
        endpoint_secret = settings.STRIPE_WEBHOOK_SECRET

        try:
            event = stripe.Webhook.construct_event(
                payload, sig_header, endpoint_secret
            )
        except (ValueError, stripe.error.SignatureVerificationError):
            return HttpResponse(status=400)

        if event["type"] == "payment_intent.succeeded":
            intent = event["data"]["object"]
            booking_id = intent["metadata"].get("booking_id")
            if booking_id:
                try:
                    booking = Booking.objects.get(id=booking_id)
                    booking.status = Booking.Status.PAID
                    booking.save(update_fields=["status"])
                except Booking.DoesNotExist:  # pragma: no cover
                    pass

        return HttpResponse(status=200)
