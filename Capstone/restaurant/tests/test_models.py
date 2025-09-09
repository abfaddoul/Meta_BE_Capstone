from django.test import TestCase
from restaurant.models import Menu, Booking
from datetime import datetime


class ModelTests(TestCase):
    def test_menu_str(self):
        m = Menu.objects.create(name="Pasta", description="Tasty", price=12.50, image_url="http://example.com/img.jpg")
        self.assertIn("Pasta", str(m))
        self.assertIn("12.50", str(m))

    def test_booking_str(self):
        b = Booking.objects.create(name="John Doe", no_of_guests=2, booking_date=datetime(2025, 1, 1, 19, 30))
        s = str(b)
        self.assertIn("John Doe", s)
        self.assertIn("2", s)
        self.assertIn("2025-01-01", s)

