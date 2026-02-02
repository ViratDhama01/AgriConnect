from django.db import models
from users.models import User

class CropData(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='crop_data')
    soil_type = models.CharField(max_length=100)
    crop_type = models.CharField(max_length=100)
    recommendations = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username}'s crop data"

class Reminder(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reminders')
    title = models.CharField(max_length=200)
    description = models.TextField()
    reminder_date = models.DateTimeField()
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Reminder for {self.user.username}: {self.title}"
