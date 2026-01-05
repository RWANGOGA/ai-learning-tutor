from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('lg', 'Luganda'),
        ('ny', 'Runyankole'),
        ('ac', 'Acholi'),
    ]
    
    # New Level choices for the Ugandan Curriculum (P1 to S6)
    LEVEL_CHOICES = [
        ('P7', 'Primary Seven'),
        ('S1', 'Senior One'),
        ('S4', 'Senior Four'),
        ('S6', 'Senior Six'),
    ]

    preferred_language = models.CharField(
        max_length=2, 
        choices=LANGUAGE_CHOICES, 
        default='en'
    )
    level = models.CharField(
        max_length=3,
        choices=LEVEL_CHOICES,
        default='S1'
    )
    is_student = models.BooleanField(default=True)
    # Allows for the "Profile Circle" in your Royal Blue dashboard
    profile_image = models.ImageField(upload_to='profiles/', null=True, blank=True)
    points = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.username} ({self.get_level_display()})"

class DiagnosticResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='diagnostics')
    subject = models.CharField(max_length=100) # e.g., "Mathematics"
    score = models.IntegerField()
    # Using JSONField to store AI-generated strengths/weaknesses as a list
    analysis_data = models.JSONField(default=dict) 
    completed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.subject} ({self.score}%)"