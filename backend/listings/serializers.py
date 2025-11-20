from rest_framework import serializers

from .models import Listing, ListingImage, MicroHub


class ListingImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListingImage
        fields = ["id", "image", "created_at"]


class MicroHubSerializer(serializers.ModelSerializer):
    class Meta:
        model = MicroHub
        fields = ["id", "name", "address", "latitude", "longitude"]


class ListingSerializer(serializers.ModelSerializer):
    images = ListingImageSerializer(many=True, read_only=True)
    owner_name = serializers.CharField(source="owner.username", read_only=True)
    micro_hub = MicroHubSerializer(read_only=True)
    micro_hub_id = serializers.PrimaryKeyRelatedField(
        source="micro_hub",
        queryset=MicroHub.objects.all(),
        write_only=True,
        required=False,
        allow_null=True,
    )

    class Meta:
        model = Listing
        fields = [
            "id",
            "owner",
            "owner_name",
            "title",
            "description",
            "category",
            "price_per_day",
            "location_text",
            "latitude",
            "longitude",
            "pickup_type",
            "micro_hub",
            "micro_hub_id",
            "condition_report",
            "blockchain_hash",
            "is_active",
            "created_at",
            "updated_at",
            "images",
        ]
        read_only_fields = [
            "owner",
            "condition_report",
            "blockchain_hash",
            "created_at",
            "updated_at",
        ]
