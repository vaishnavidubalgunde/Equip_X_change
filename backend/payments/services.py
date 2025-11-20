from decimal import Decimal

import stripe
from django.conf import settings

from bookings.models import Booking


stripe.api_key = settings.STRIPE_SECRET_KEY


def create_payment_intent(booking: Booking) -> dict:
    """Create a Stripe PaymentIntent for a booking.

    Returns the PaymentIntent object as a dict.
    """

    amount_decimal: Decimal = booking.total_price
    amount_cents = int(amount_decimal * 100)

    intent = stripe.PaymentIntent.create(
        amount=amount_cents,
        currency=settings.STRIPE_CURRENCY,
        metadata={
            "booking_id": str(booking.id),
            "listing_id": str(booking.listing_id),
            "renter_id": str(booking.renter_id),
        },
    )
    return intent
