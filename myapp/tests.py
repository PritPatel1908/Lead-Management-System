from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class LoginViewTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user(
            username='login-test',
            email='login-test@example.com',
            password='test-password-123',
        )

    def test_valid_credentials_log_in_through_standard_form(self):
        response = self.client.post(
            reverse('login'),
            {'username': 'login-test', 'password': 'test-password-123', 'next': '/'},
        )

        self.assertRedirects(response, '/')
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_invalid_credentials_show_form_error(self):
        response = self.client.post(
            reverse('login'),
            {'username': 'login-test', 'password': 'wrong-password'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter a correct username and password')
