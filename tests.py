from django.contrib.auth.models import User
from django.test import TestCase


class LoungeAuthTests(TestCase):
    def setUp(self):
        User.objects.create_user('member', password='Test-pass-123')

    def test_signed_out_visitor_is_redirected(self):
        response = self.client.get('/dashboard/')
        self.assertRedirects(response, '/?next=/dashboard/')

    def test_wrong_password_is_rejected(self):
        response = self.client.post('/', {'username': 'member', 'password': 'wrong'})
        self.assertContains(response, 'Invalid username or password.')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_login_then_logout(self):
        response = self.client.post('/', {'username': 'member', 'password': 'Test-pass-123'})
        self.assertRedirects(response, '/dashboard/')
        self.assertContains(self.client.get('/dashboard/'), 'Welcome, member!')
        self.assertRedirects(self.client.post('/logout/'), '/')
        self.assertEqual(self.client.get('/dashboard/').status_code, 302)
