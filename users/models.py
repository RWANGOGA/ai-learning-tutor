from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # --- Localized Identity ---
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('lg', 'Luganda'),
        ('ny', 'Runyankole'),
        ('ac', 'Acholi'),
    ]
    
    # Ugandan Curriculum Levels (P1 to S6)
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
    
    academic_level = models.CharField(
        max_length=3,
        choices=LEVEL_CHOICES,
        default='S1'
    )

    # --- Gamification (The Dashboard Soul) ---
    # 'points' is the total XP earned (Sunset Orange progress bar logic)
    points = models.IntegerField(default=0)
    
    # 'rank' is the user's level-up status (e.g., Level 1: Novice, Level 10: Master)
    rank = models.IntegerField(default=1)
    
    is_student = models.BooleanField(default=True)
    
    # Profile Circle for the Royal Blue Dashboard
    profile_image = models.ImageField(upload_to='profiles/', null=True, blank=True)

    @property
    def xp_to_next_level(self):
        """Returns percentage (0-100) for the Sunset Orange progress bar"""
        # Example: Every 1000 points is a new rank
        return (self.points % 1000) / 10

    def __str__(self):
        return f"{self.username} ({self.academic_level})"

class DiagnosticResult(models.Model):
    """Stores the results of the initial AI assessment"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='diagnostics')
    subject = models.CharField(max_length=100) # e.g., "Mathematics"
    score = models.IntegerField()
    
    # Stores AI-generated strengths/weaknesses (JSON format)
    # Example: {"strengths": ["Algebra"], "weaknesses": ["Geometry"]}
    analysis_data = models.JSONField(default=dict) 
    
    completed_at = models.DateTimeField(auto_now_add=True)
    district = models.CharField(max_length=100, default="Kampala")
    academic_level = models.CharField(max_length=5, default="S1")

    def __str__(self):
        return f"{self.user.username} - {self.subject} ({self.score}%)"