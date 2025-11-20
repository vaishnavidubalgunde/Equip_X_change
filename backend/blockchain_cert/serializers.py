try:
    from rest_framework import serializers
except ModuleNotFoundError as exc:  # pragma: no cover - defensive guard
    raise ImportError(
        "Django REST Framework is required for blockchain certification features. "
        "Please install 'djangorestframework'."
    ) from exc


class GenerateCertificateSerializer(serializers.Serializer):
    listing_id = serializers.IntegerField()


class CertificateSerializer(serializers.Serializer):
    hash = serializers.CharField()
    previous_hash = serializers.CharField()
    payload = serializers.JSONField()
    timestamp = serializers.CharField()

