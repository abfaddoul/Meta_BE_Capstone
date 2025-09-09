from django.db import models


class Menu(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image_url = models.URLField(blank=True)

    def __str__(self) -> str:
        return f"{self.name} - ${self.price}"


class Booking(models.Model):
    name = models.CharField(max_length=100)
    no_of_guests = models.PositiveIntegerField()
    booking_date = models.DateTimeField()

    def __str__(self) -> str:
        return f"{self.name} ({self.no_of_guests}) on {self.booking_date:%Y-%m-%d %H:%M}"

