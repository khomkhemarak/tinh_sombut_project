from django.db import models
from django.contrib.auth.models import User

class TransportType(models.TextChoices):
    BUS = 'BUS', 'Bus'
    VAN = 'VAN', 'Van'
    BOAT = 'BOAT', 'Boat'

class Trip(models.Model):
    transport_type = models.CharField(max_length=4, choices=TransportType.choices)
    company_name = models.CharField(max_length=100)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.DateTimeField()
    
    # Change 'decimal_digits' to 'decimal_places' here:
    price = models.DecimalField(max_digits=10, decimal_places=2) 
    
    total_seats = models.IntegerField()

    def __str__(self):
        return f"{self.company_name} - {self.origin} to {self.destination}"
    

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    trip = models.ForeignKey('Trip', on_delete=models.CASCADE)
    booked_at = models.DateTimeField(auto_now_add=True)

    def __cl__(self):
        return f"{self.user.username} booked {self.trip}"