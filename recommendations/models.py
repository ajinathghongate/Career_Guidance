from django.db import models
from django.conf import settings
from tests.models import Result

class CareerRecommendation(models.Model):
    class GenType(models.TextChoices):
        SYSTEM = 'SYSTEM', 'System'
        EXPERT = 'EXPERT', 'Expert'

    result = models.ForeignKey(Result, on_delete=models.CASCADE, related_name='recommendations')
    career_name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    generated_by_type = models.CharField(max_length=10, choices=GenType.choices)
    generated_by_id = models.IntegerField(null=True, blank=True)
    confidence_score = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.career_name} ({self.confidence_score:.0%})"
