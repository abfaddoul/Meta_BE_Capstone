from django.test import TestCase
from django.urls import reverse


class StaticViewsTests(TestCase):
    def test_home_page(self):
        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Little Lemon')

    def test_about_page(self):
        res = self.client.get('/about/')
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'About Little Lemon')

