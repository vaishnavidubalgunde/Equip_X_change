from django.contrib.auth import get_user_model
from rest_framework import serializers


User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "phone",
            "is_verified",
            "role",
            "rating",
        ]


class RegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "phone",
            "password",
            "role",
        ]

    def create(self, validated_data):
        if not validated_data.get("username"):
            validated_data["username"] = self._generate_username(validated_data["email"])

        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def _generate_username(self, email: str) -> str:
        base_username = email.split("@")[0]
        candidate = base_username
        counter = 0

        while User.objects.filter(username=candidate).exists():
            counter += 1
            candidate = f"{base_username}{counter}"

        return candidate
