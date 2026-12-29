from django.urls import reverse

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
    def test_slot_booking_prevents_overlap(self):
        self.client.force_login(self.seeker)
        day = timezone.localdate() + timedelta(days=1)
        value = day.isoformat() + "T10:00"
        url = reverse("create_booking", args=[self.space.pk])
        self.assertEqual(self.client.post(url, {"slot_start": value}).status_code, 302)
        booking = Booking.objects.get(space=self.space)
        self.assertEqual(booking.total_amount, self.space.price_per_hour)
        self.assertEqual(booking.end_time - booking.start_time, timedelta(hours=1))
        response = self.client.get(url, {"date": day.isoformat()})
        slot = next(s for s in response.context["slots"] if s["value"] == value)
        self.assertFalse(slot["available"])
        self.client.post(url, {"slot_start": value})
        self.assertEqual(Booking.objects.filter(space=self.space).count(), 1)

    def test_rejects_non_hour_slot(self):
        self.client.force_login(self.seeker)
        day = timezone.localdate() + timedelta(days=1)
        url = reverse("create_booking", args=[self.space.pk])
        self.client.post(url, {"slot_start": day.isoformat() + "T10:30"})
        self.assertFalse(Booking.objects.filter(space=self.space).exists())
