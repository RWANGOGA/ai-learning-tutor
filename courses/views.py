from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.db.models import Count

from .models import Subject, Lesson, Quiz
from .serializers import SubjectSerializer # We'll create this next
from users.models import User

# --- STUDENT VIEWS ---

class StudentCourseListView(generics.ListAPIView):
    """
    Shows subjects matching the logged-in student's academic level.
    """
    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # Only show work that matches the student's level (e.g., S1)
        return Subject.objects.filter(level=user.academic_level)

# --- ADMIN / CREATOR VIEWS ---

class AdminAnalyticsView(APIView):
    """
    Shows the 'Headmaster' total student counts and geographical distribution.
    """
    permission_classes = [IsAdminUser] # Strictly for Admin/Staff

    def get(self, request):
        total_students = User.objects.count()
        # Grouping by district helps you see where your app is most popular
        district_stats = User.objects.values('district').annotate(count=Count('id'))
        
        return Response({
            "total_students": total_students,
            "district_stats": list(district_stats)
        })

class LessonCreateView(generics.CreateAPIView):
    """
    Custom view for your Admin Dashboard to quickly upload a lesson.
    """
    permission_classes = [IsAdminUser]
    # You'll use a LessonSerializer here later