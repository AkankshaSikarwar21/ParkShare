
from django.test import TestCase
from django.urls import reverse
from .models import User

class UserModelTests(TestCase):

    def test_user_creation(self):
        user = User.objects.create_user(
            username="testowner",
            email="owner@example.com",
            password="TestPassword123!",
            role="OWNER"
        )

        self.assertEqual(user.username, "testowner")
        self.assertEqual(user.role, "OWNER")

    def test_default_role(self):
        user = User.objects.create_user(
            username="testseeker",
            password="TestPassword123!"
        )

        self.assertEqual(user.role, "SEEKER")

class AccountPageTests(TestCase):

    def test_register_page_loads(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)