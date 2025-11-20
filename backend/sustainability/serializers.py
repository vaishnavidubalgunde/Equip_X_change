from rest_framework import serializers

from .models import ImpactRecord


class ImpactRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImpactRecord
        fields = [
            "id",
            "booking",
            "co2_saved",
            "water_saved",
            "metal_saved",
            "created_at",
        ]


class ImpactSummarySerializer(serializers.Serializer):
    total_co2_saved = serializers.FloatField()
    total_water_saved = serializers.FloatField()
    total_metal_saved = serializers.FloatField()
