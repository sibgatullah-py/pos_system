from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient


class AuthRegistrationTest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_user(self):
        url = "/api/auth/registration/"
        payload = {
            "email": "testuser@example.com",
            "password1": "StrongPass1234",
            "password2": "StrongPass1234",
        }
        resp = self.client.post(url, payload, format="json")
        self.assertIn(resp.status_code, (200, 201))
        self.assertIn("key", resp.data)
