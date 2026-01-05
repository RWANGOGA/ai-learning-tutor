from django.urls import path
from .views import get_user_profile, RegisterView

urlpatterns = [
    path('profile/', get_user_profile, name='profile'),
    path('register/', RegisterView.as_view(), name='register'),
]