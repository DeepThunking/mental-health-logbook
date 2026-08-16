from django.contrib.auth import get_user_model
from django.test import TestCase

User = get_user_model()


class HealthCheckTests(TestCase):
    def test_health_check_endpoint(self):
        response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")


class AuthPageTests(TestCase):
    def test_login_page_is_available(self):
        response = self.client.get("/login/")
        self.assertEqual(response.status_code, 200)

    def test_signup_page_is_available(self):
        response = self.client.get("/signup/")
        self.assertEqual(response.status_code, 200)

    def test_user_can_sign_up(self):
        response = self.client.post(
            "/signup/",
            {
                "username": "newuser",
                "email": "newuser@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="newuser").exists())
