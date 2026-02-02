from django.db import models
from users.models import User

class Fertilizer(models.Model):
    supplier = models.ForeignKey(User, on_delete=models.CASCADE, related_name='fertilizers')
    fertilizer_type = models.CharField(max_length=100)
    quantity = models.CharField(max_length=100)  # e.g., "50 kg bags"
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location_lat = models.FloatField(null=True, blank=True)
    location_lng = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.fertilizer_type} - {self.quantity}"
