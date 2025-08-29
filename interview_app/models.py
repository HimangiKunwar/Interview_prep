from django.db import models
from django.contrib.auth.models import User

class InterviewResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='interview_results')
    role = models.CharField(max_length=100)
    question = models.TextField()
    answer = models.TextField()
    score = models.DecimalField(max_digits=5, decimal_places=2)
    feedback = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.role} - {self.score}"