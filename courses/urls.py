from django.urls import path
from .views import StudentCourseListView, AdminAnalyticsView

urlpatterns = [
    path('student/my-courses/', StudentCourseListView.as_view(), name='student-courses'),
    path('admin/analytics/', AdminAnalyticsView.as_view(), name='admin-analytics'),
]