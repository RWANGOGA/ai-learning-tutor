from django.contrib import admin
# Update this line to include 'include'
from django.urls import path, include 
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from users.views import get_user_profile, RegisterView 

urlpatterns = [
    # The "Control Room" (Django's built-in admin)
    path('admin/', admin.site.urls),
    
    # Login & Token Refresh
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Registration
    path('api/register/', RegisterView.as_view(), name='register'),
    
    # Course endpoints - This now works because 'include' is imported!
    path('api/courses/', include('courses.urls')),
    
    # Profile Data for the Dashboard
    path('api/profile/', get_user_profile, name='user_profile'),
]