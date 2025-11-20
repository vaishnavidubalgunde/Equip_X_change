from django.conf import settings
from django.db import models


class MicroHub(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField()
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    operator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="operated_hubs",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    def __str__(self) -> str:  # pragma: no cover
        return self.name


class Listing(models.Model):
    class Category(models.TextChoices):
        CONSTRUCTION = "construction", "Construction"
        EVENTS = "events", "Events"
        TOOLS = "tools", "Tools"
        OTHER = "other", "Other"

    class PickupType(models.TextChoices):
        HOME_DELIVERY = "home_delivery", "Home delivery"
        HUB_PICKUP = "hub_pickup", "Hub pickup"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="listings",
        on_delete=models.CASCADE,
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(
        max_length=64,
        choices=Category.choices,
        default=Category.OTHER,
    )
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    location_text = models.CharField(max_length=255)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    pickup_type = models.CharField(
        max_length=32,
        choices=PickupType.choices,
        default=PickupType.HUB_PICKUP,
    )
    micro_hub = models.ForeignKey(
        MicroHub,
        related_name="listings",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    condition_report = models.JSONField(null=True, blank=True)
    blockchain_hash = models.CharField(max_length=128, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:  # pragma: no cover
        return self.title


def listing_image_upload_to(instance: "ListingImage", filename: str) -> str:
    return f"listings/{instance.listing_id}/{filename}"


class ListingImage(models.Model):
    listing = models.ForeignKey(
        Listing,
        related_name="images",
        on_delete=models.CASCADE,
    )
    image = models.ImageField(upload_to=listing_image_upload_to)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:  # pragma: no cover
        return f"Image for {self.listing_id}"
