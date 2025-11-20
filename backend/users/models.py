from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        OWNER = "owner", "Owner"
        RENTER = "renter", "Renter"
        ADMIN = "admin", "Admin"
        HUB_OPERATOR = "hub_operator", "Hub Operator"

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=32, blank=True)
    is_verified = models.BooleanField(default=False)
    role = models.CharField(max_length=32, choices=Role.choices, default=Role.RENTER)
    rating = models.FloatField(default=0.0)

    def __str__(self) -> str:  # pragma: no cover
        return self.username or self.email
