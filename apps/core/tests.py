from django.test import SimpleTestCase
from django.urls import reverse


class CoreViewsTests(SimpleTestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_404_page_loads(self):
        response = self.client.get('/does-not-exist/')
        self.assertEqual(response.status_code, 404)
