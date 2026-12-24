from django.conf import settings
from django.db import models


class Menu(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )
    category = models.CharField(max_length=100)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    reservation_date = models.DateField()

    reservation_time = models.TimeField()

    number_of_guests = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.customer.username} - {self.reservation_date}"