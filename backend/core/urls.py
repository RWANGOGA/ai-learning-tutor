from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
# We must import the profile view we created in the users app
from users.views import get_user_profile 

urlpatterns = [
    # The "Control Room" for manual data entry
    path('admin/', admin.site.urls),
    
    # Authentication endpoints for the Student Login
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # The "User Profile" endpoint to feed real data to the Dashboard
    path('api/profile/', get_user_profile, name='user_profile'),
]