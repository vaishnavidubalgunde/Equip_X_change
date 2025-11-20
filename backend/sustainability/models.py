from django.db import models

from bookings.models import Booking


class ImpactRecord(models.Model):
    booking = models.OneToOneField(
        Booking,
        related_name="impact_record",
        on_delete=models.CASCADE,
    )
    co2_saved = models.FloatField(help_text="kg CO2 equivalent saved")
    water_saved = models.FloatField(help_text="liters of water saved")
    metal_saved = models.FloatField(help_text="kg of metal saved")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:  # pragma: no cover
        return f"Impact for booking {self.booking_id}"
