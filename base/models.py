from django.db import models
from django.utils import timezone

class Flight(models.Model):
    airline = models.CharField(max_length=100)
    depart = models.CharField(max_length=100)
    arrive = models.CharField(max_length=100)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    price = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.airline} - {self.depart} → {self.arrive}"


class Booking(models.Model):
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)

    passenger_name = models.CharField(max_length=100, default="Unknown")
    passenger_email = models.EmailField(default="unknown@example.com")
    passenger_phone = models.CharField(max_length=20, default="0000000000")
    passenger_address = models.CharField(max_length=200)

    seats = models.IntegerField(default=1)

    booked_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.passenger_name} - {self.flight}"
