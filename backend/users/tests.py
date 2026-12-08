from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase

User = get_user_model()

PASSWORD = "StrongPass123"


class RegisterTests(APITestCase):
    def setUp(self):
        self.url = reverse("register")

    def payload(self, **overrides):
        data = {"email": "ada@example.com", "password": PASSWORD, "role": "seeker"}
        data.update(overrides)
        return data

    def test_register_success(self):
        response = self.client.post(self.url, self.payload(), format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["email"], "ada@example.com")
        self.assertNotIn("password", response.data)
        self.assertTrue(User.objects.filter(email="ada@example.com").exists())

    def test_password_is_hashed(self):
        self.client.post(self.url, self.payload(), format="json")
        user = User.objects.get(email="ada@example.com")
        self.assertNotEqual(user.password, PASSWORD)
        self.assertTrue(user.check_password(PASSWORD))

    def test_email_is_stored_lowercase(self):
        response = self.client.post(
            self.url, self.payload(email="Ada@Example.COM"), format="json"
        )
        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(email="ada@example.com").exists())

    def test_duplicate_email_rejected(self):
        self.client.post(self.url, self.payload(), format="json")
        response = self.client.post(self.url, self.payload(), format="json")
        self.assertEqual(response.status_code, 400)

    def test_duplicate_email_different_case_rejected(self):
        self.client.post(self.url, self.payload(), format="json")
        response = self.client.post(
            self.url, self.payload(email="ADA@EXAMPLE.COM"), format="json"
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(User.objects.count(), 1)

    def test_invalid_role_rejected(self):
        response = self.client.post(self.url, self.payload(role="admin"), format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("role", response.data)

    def test_missing_role_rejected(self):
        data = self.payload()
        del data["role"]
        response = self.client.post(self.url, data, format="json")
        self.assertEqual(response.status_code, 400)

    def test_invalid_email_rejected(self):
        response = self.client.post(
            self.url, self.payload(email="notanemail"), format="json"
        )
        self.assertEqual(response.status_code, 400)

    def test_weak_password_rejected(self):
        response = self.client.post(self.url, self.payload(password="123"), format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("password", response.data)

    def test_cannot_register_as_staff_or_superuser(self):
        response = self.client.post(
            self.url,
            self.payload(is_staff=True, is_superuser=True),
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        user = User.objects.get(email="ada@example.com")
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)


class LoginTests(APITestCase):
    def setUp(self):
        self.url = reverse("login")
        self.user = User.objects.create_user(
            email="ada@example.com", password=PASSWORD, role=User.Role.SEEKER
        )

    def login(self, email, password):
        return self.client.post(
            self.url, {"email": email, "password": password}, format="json"
        )

    def test_login_success(self):
        response = self.login("ada@example.com", PASSWORD)
        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_login_with_uppercase_email(self):
        response = self.login("ADA@EXAMPLE.COM", PASSWORD)
        self.assertEqual(response.status_code, 200)

    def test_login_wrong_password(self):
        response = self.login("ada@example.com", "WrongPass999")
        self.assertEqual(response.status_code, 401)
        self.assertNotIn("access", response.data)

    def test_login_unknown_email(self):
        response = self.login("nobody@example.com", PASSWORD)
        self.assertEqual(response.status_code, 401)

    def test_login_missing_password(self):
        response = self.client.post(
            self.url, {"email": "ada@example.com"}, format="json"
        )
        self.assertEqual(response.status_code, 400)

    def test_inactive_user_cannot_login(self):
        self.user.is_active = False
        self.user.save()
        response = self.login("ada@example.com", PASSWORD)
        self.assertEqual(response.status_code, 401)


class UserTests(APITestCase):
    def setUp(self):
        self.url = reverse("user")
        self.user = User.objects.create_user(
            email="ada@example.com", password=PASSWORD, role=User.Role.EMPLOYER
        )

    def get_access_token(self):
        response = self.client.post(
            reverse("login"),
            {"email": "ada@example.com", "password": PASSWORD},
            format="json",
        )
        return response.data["access"]

    def test_user_requires_authentication(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 401)

    def test_user_with_valid_token(self):
        token = self.get_access_token()
        response = self.client.get(self.url, HTTP_AUTHORIZATION=f"Bearer {token}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["email"], "ada@example.com")
        self.assertEqual(response.data["role"], "employer")
        self.assertNotIn("password", response.data)

    def test_user_with_invalid_token(self):
        response = self.client.get(self.url, HTTP_AUTHORIZATION="Bearer abc123")
        self.assertEqual(response.status_code, 401)

    def test_user_rejects_refresh_token(self):
        login = self.client.post(
            reverse("login"),
            {"email": "ada@example.com", "password": PASSWORD},
            format="json",
        )
        refresh = login.data["refresh"]
        response = self.client.get(self.url, HTTP_AUTHORIZATION=f"Bearer {refresh}")
        self.assertEqual(response.status_code, 401)


class RefreshTests(APITestCase):
    def setUp(self):
        User.objects.create_user(
            email="ada@example.com", password=PASSWORD, role=User.Role.SEEKER
        )

    def test_refresh_returns_new_access_token(self):
        login = self.client.post(
            reverse("login"),
            {"email": "ada@example.com", "password": PASSWORD},
            format="json",
        )
        response = self.client.post(
            reverse("token-refresh"), {"refresh": login.data["refresh"]}, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.data)

    def test_refresh_with_invalid_token(self):
        response = self.client.post(
            reverse("token-refresh"), {"refresh": "garbage"}, format="json"
        )
        self.assertEqual(response.status_code, 401)


class UserModelTests(APITestCase):
    def test_default_role_is_seeker(self):
        user = User.objects.create_user(email="a@example.com", password=PASSWORD)
        self.assertEqual(user.role, User.Role.SEEKER)

    def test_save_lowercases_email(self):
        user = User.objects.create_user(email="Mixed@Example.COM", password=PASSWORD)
        self.assertEqual(user.email, "mixed@example.com")

    def test_create_superuser_flags_and_lowercase_email(self):
        admin = User.objects.create_superuser(
            email="Admin@Example.com", password=PASSWORD
        )
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
        self.assertEqual(admin.email, "admin@example.com")

    def test_create_user_without_email_fails(self):
        with self.assertRaises(ValueError):
            User.objects.create_user(email="", password=PASSWORD)