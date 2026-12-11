
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Complaint

User = get_user_model()

class ComplaintTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )

    def test_complaint_creation(self):

        complaint = Complaint.objects.create(
            user=self.user,
            category="BOOKING",
            subject="Booking problem",
            description="My booking is not confirmed."
        )

        self.assertEqual(complaint.status, "OPEN")
        self.assertEqual(complaint.user, self.user)

    def test_complaint_list_requires_login(self):

        response = self.client.get(reverse("my_complaints"))

        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_can_view_complaints(self):

        self.client.login(
            username="testuser",
            password="TestPassword123!"
        )

        response = self.client.get(reverse("my_complaints"))

        self.assertEqual(response.status_code, 200)