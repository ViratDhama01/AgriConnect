from django.db import models
from users.models import User

class Equipment(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='equipment')
    equipment_type = models.CharField(max_length=100)
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    capacity = models.CharField(max_length=100)  # e.g., "5 tons"
    rental_rate = models.DecimalField(max_digits=10, decimal_places=2)
    availability = models.BooleanField(default=True)
    location_lat = models.FloatField(null=True, blank=True)
    location_lng = models.FloatField(null=True, blank=True)
    delivery_available = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.make} {self.model} - {self.equipment_type}"
