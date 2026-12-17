from django.test import Client, TestCase
from django.urls import reverse
from .models import UserName


class GreetingTests(TestCase):
    def test_get_form(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Submit')
        self.assertEqual(UserName.objects.count(), 0)

    def test_valid_name_saved_and_displayed(self):
        response = self.client.post(reverse('index'), {'name': 'Анна'})
        self.assertContains(response, 'Привет, Анна!')
        self.assertTrue(UserName.objects.filter(name='Анна').exists())

    def test_empty_or_whitespace_name(self):
        for name in ('', '   '):
            response = self.client.post(reverse('index'), {'name': name})
            self.assertContains(response, 'Пожалуйста, введите имя.')
        self.assertEqual(UserName.objects.count(), 0)

    def test_length_boundary(self):
        response = self.client.post(reverse('index'), {'name': 'А' * 100})
        self.assertContains(response, 'Привет,')
        self.assertEqual(UserName.objects.count(), 1)
        self.client.post(reverse('index'), {'name': 'А' * 101})
        self.assertEqual(UserName.objects.count(), 1)

    def test_csrf_rejects_missing_token(self):
        client = Client(enforce_csrf_checks=True)
        response = client.post(reverse('index'), {'name': 'Анна'})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(UserName.objects.count(), 0)

    def test_html_escaped(self):
        response = self.client.post(reverse('index'), {'name': '<script>alert(1)</script>'})
        self.assertContains(response, '&lt;script&gt;')
        self.assertNotContains(response, '<script>alert(1)</script>')
