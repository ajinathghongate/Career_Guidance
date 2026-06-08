from django.db import models
from django.conf import settings

class Test(models.Model):
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=100)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='created_tests')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Question(models.Model):
    SOURCE_TYPES = (
        ('ADMIN', 'Admin'),
        ('EXPERT', 'Expert'),
    )
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name='questions')
    question_text = models.TextField()
    options = models.JSONField(default=dict)
    correct_opt = models.CharField(max_length=100, blank=True)
    source_type = models.CharField(max_length=10, choices=SOURCE_TYPES)
    source_id = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.test.name}: {self.question_text[:30]}"

class Result(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    test = models.ForeignKey(Test, on_delete=models.CASCADE)
    score = models.FloatField(default=0)
    analysis = models.TextField(blank=True)
    date_taken = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.test} ({self.score})"
