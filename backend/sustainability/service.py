from __future__ import annotations

from dataclasses import dataclass

from bookings.models import Booking


@dataclass
class ImpactEstimate:
    co2_saved: float
    water_saved: float
    metal_saved: float


CATEGORY_FACTORS = {
    "construction": ImpactEstimate(co2_saved=25.0, water_saved=150.0, metal_saved=5.0),
    "events": ImpactEstimate(co2_saved=10.0, water_saved=80.0, metal_saved=2.0),
    "tools": ImpactEstimate(co2_saved=5.0, water_saved=40.0, metal_saved=1.0),
    "other": ImpactEstimate(co2_saved=3.0, water_saved=20.0, metal_saved=0.5),
}


def estimate_impact(days: int, category: str) -> ImpactEstimate:
    base = CATEGORY_FACTORS.get(category or "other", CATEGORY_FACTORS["other"])
    multiplier = max(1, days)
    return ImpactEstimate(
        co2_saved=base.co2_saved * multiplier,
        water_saved=base.water_saved * multiplier,
        metal_saved=base.metal_saved * multiplier,
    )


def create_impact_for_booking(booking: Booking):
    from .models import ImpactRecord

    days = (booking.end_date - booking.start_date).days or 1
    category = booking.listing.category
    estimate = estimate_impact(days, category)

    ImpactRecord.objects.update_or_create(
        booking=booking,
        defaults={
            "co2_saved": estimate.co2_saved,
            "water_saved": estimate.water_saved,
            "metal_saved": estimate.metal_saved,
        },
    )
