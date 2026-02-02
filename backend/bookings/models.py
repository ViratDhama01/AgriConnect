from django.db import models
from users.models import User
from equipment.models import Equipment
from labor.models import Job

class Booking(models.Model):
    BOOKING_TYPE_CHOICES = [
        ('equipment', 'Equipment'),
        ('job', 'Job'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    booking_type = models.CharField(max_length=10, choices=BOOKING_TYPE_CHOICES)
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, null=True, blank=True)
    job = models.ForeignKey(Job, on_delete=models.CASCADE, null=True, blank=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    payment_status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('paid', 'Paid'), ('failed', 'Failed')], default='pending')
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.booking_type == 'equipment':
            return f"Booking for {self.equipment} by {self.user.username}"
        else:
            return f"Booking for {self.job} by {self.user.username}"
