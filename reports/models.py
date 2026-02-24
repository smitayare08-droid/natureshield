from django.db import models
from django.contrib.auth.models import User

class AnimalReport(models.Model):
    animal_name = models.CharField(max_length=100)
    species_type = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField()
    date_seen = models.DateField()
    reporter = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.animal_name} reported by {self.reporter.username}"
