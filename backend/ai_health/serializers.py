from rest_framework import serializers


class PredictRequestSerializer(serializers.Serializer):
    listing_id = serializers.IntegerField()


class PredictResponseSerializer(serializers.Serializer):
    label = serializers.CharField()
    confidence = serializers.FloatField()
    suggestions = serializers.ListField(child=serializers.CharField())
