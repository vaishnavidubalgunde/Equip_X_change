from datetime import timedelta

from django.utils import timezone
from rest_framework import serializers

from listings.models import Listing

from .models import Booking, Review


class BookingSerializer(serializers.ModelSerializer):
    listing_title = serializers.CharField(source="listing.title", read_only=True)
    owner_id = serializers.IntegerField(source="listing.owner_id", read_only=True)

    class Meta:
        model = Booking
        fields = [
            "id",
            "listing",
            "listing_title",
            "owner_id",
            "renter",
            "start_date",
            "end_date",
            "status",
            "total_price",
            "stripe_intent_id",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "renter",
            "status",
            "total_price",
            "stripe_intent_id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        listing: Listing = attrs["listing"]
        start_date = attrs["start_date"]
        end_date = attrs["end_date"]

        if end_date <= start_date:
            raise serializers.ValidationError("End date must be after start date.")

        if start_date < timezone.now().date():
            raise serializers.ValidationError("Start date cannot be in the past.")

        # naive availability check: ensure no overlapping bookings
        overlapping = Booking.objects.filter(
            listing=listing,
            status__in=[
                Booking.Status.PENDING,
                Booking.Status.CONFIRMED,
                Booking.Status.PAID,
            ],
            start_date__lt=end_date,
            end_date__gt=start_date,
        ).exists()
        if overlapping:
            raise serializers.ValidationError("Listing is not available for these dates.")

        return attrs

    def create(self, validated_data):
        listing: Listing = validated_data["listing"]
        start_date = validated_data["start_date"]
        end_date = validated_data["end_date"]
        days = (end_date - start_date).days or 1
        total_price = listing.price_per_day * days
        validated_data["total_price"] = total_price
        return super().create(validated_data)


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = [
            "id",
            "from_user",
            "to_user",
            "listing",
            "booking",
            "rating",
            "text",
            "created_at",
        ]
        read_only_fields = ["from_user", "created_at"]
