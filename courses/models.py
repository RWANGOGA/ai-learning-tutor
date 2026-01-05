from django.db import models

class Subject(models.Model):
    LEVEL_CHOICES = [
        ('P7', 'Primary Seven'),
        ('S1', 'Senior One'),
        ('S4', 'Senior Four'),
        ('S6', 'Senior Six'),
    ]
    name = models.CharField(max_length=100) # e.g., Mathematics
    level = models.CharField(max_length=5, choices=LEVEL_CHOICES)
    description = models.TextField(blank=True)
    icon_name = models.CharField(max_length=50, default="BookOpen") # For Lucide icons

    def __str__(self):
        return f"{self.name} ({self.level})"

class Lesson(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    video_url = models.URLField(blank=True, help_text="Link to YouTube or Vimeo")
    notes = models.TextField(help_text="The reading material for this lesson")
    order = models.PositiveIntegerField(default=1)
    xp_reward = models.IntegerField(default=50)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.subject.name} - {self.title}"
    

class Quiz(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='quizzes')
    question = models.TextField()
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    correct_answer = models.CharField(max_length=1, choices=[('A','A'),('B','B'),('C','C'),('D','D')])

    def __str__(self):
        return f"Quiz for {self.lesson.title}"    

# Create your models here.
