from django.db import models
from django.conf import settings

class Expert(models.Model):
    name = models.CharField(max_length=150)
    expertise_area = models.CharField(max_length=150)
    hired_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='hired_experts')
    contact_info = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.expertise_area})"
