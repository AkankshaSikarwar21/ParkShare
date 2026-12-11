
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

from parking.models import ParkingSpace
from .models import Booking

User = get_user_model()

class BookingModelTests(TestCase):

    def setUp(self):
        self.owner = User.objects.create_user(
            username="owner",
            password="TestPassword123!",
            role="OWNER"
        )

        self.seeker = User.objects.create_user(
            username="seeker",
            password="TestPassword123!",
            role="SEEKER"
        )

        self.space = ParkingSpace.objects.create(
            owner=self.owner,
            title="Main Street Parking",
            description="Covered parking",
            address="Main Street",
            city="Vidisha",
            vehicle_type="Four Wheeler",
            price_per_hour=30,
            is_available=True
        )

    def test_booking_creation(self):
        start = timezone.now() + timedelta(hours=1)
        end = start + timedelta(hours=2)

        booking = Booking.objects.create(
            seeker=self.seeker,
            space=self.space,
            start_time=start,
            end_time=end,
            total_amount=60
        )

        self.assertEqual(booking.status, Booking.PENDING)
        self.assertEqual(booking.total_amount, 60)

    def test_booking_duration(self):
        start = timezone.now()
        end = start + timedelta(hours=3)

        booking = Booking(
            seeker=self.seeker,
            space=self.space,
            start_time=start,
            end_time=end,
            total_amount=90
        )

        self.assertEqual(booking.duration_hours, 3)