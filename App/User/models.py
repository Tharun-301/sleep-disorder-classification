from django.db import models

# Create your models here.

class SleepDisorderPrediction(models.Model):
    gender = models.CharField(max_length=10)
    age = models.PositiveIntegerField()
    occupation = models.CharField(max_length=50)
    sleep_duration = models.FloatField()
    quality_of_sleep = models.PositiveIntegerField()
    physical_activity = models.PositiveIntegerField()
    stress_level = models.PositiveIntegerField()
    bmi_category = models.CharField(max_length=20)
    blood_pressure = models.CharField(max_length=20)
    heart_rate = models.PositiveIntegerField()
    daily_steps = models.PositiveIntegerField()
    prediction_result = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.gender}, {self.prediction_result} ({self.timestamp})"
