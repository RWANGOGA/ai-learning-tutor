from rest_framework import serializers
from .models import Subject, Lesson, Quiz

class QuizSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quiz
        fields = ['id', 'question', 'option_a', 'option_b', 'option_c', 'option_d', 'correct_answer']

class LessonSerializer(serializers.ModelSerializer):
    # This includes the quizzes related to this lesson
    quizzes = QuizSerializer(many=True, read_only=True)

    class Meta:
        model = Lesson
        # FIXED: Changed 'content' to 'notes' to match your models.py
        fields = ['id', 'title', 'video_url', 'notes', 'order', 'xp_reward', 'quizzes']

class SubjectSerializer(serializers.ModelSerializer):
    # This nests the lessons inside the subject
    lessons = LessonSerializer(many=True, read_only=True)

    class Meta:
        model = Subject
        # Added 'description' as well since it exists in your models.py
        fields = ['id', 'name', 'level', 'description', 'icon_name', 'lessons']