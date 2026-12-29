from django.core.validators import MinValueValidator, MaxValueValidator

from django.conf import settings
from django.db import models

class ParkingSpace(models.Model):

    VEHICLE_CHOICES = [
        ("Two Wheeler", "Two Wheeler"),
        ("Four Wheeler", "Four Wheeler"),
        ("Any", "Any"),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="parking_spaces"
    )

    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)

    vehicle_type = models.CharField(
        max_length=30,
        choices=VEHICLE_CHOICES,
        default="Four Wheeler"
    )

    price_per_hour = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, validators=[MinValueValidator(-90), MaxValueValidator(90)])
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, validators=[MinValueValidator(-180), MaxValueValidator(180)])

    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.city}"