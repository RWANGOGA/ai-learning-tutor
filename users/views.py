from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.mail import send_mail
from .models import User

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_profile(request):
    user = request.user
    return Response({
        "username": user.username,
        "points": user.points,
        "rank": user.rank,
        "academic_level": user.get_academic_level_display(),
        "preferred_language": user.preferred_language,
        "initials": user.username[:2].upper() if user.username else "ST"
    })

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        data = request.data
        try:
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                academic_level=data.get('academic_level', 'S1'),
                preferred_language=data.get('preferred_language', 'en')
            )

            # Send Email (View results in Terminal)
            send_mail(
                'Welcome to AI Tutor!',
                f"Hello {user.username}, your account for {user.get_academic_level_display()} is ready!",
                'support@aitutor.ug',
                [user.email],
                fail_silently=False,
            )

            refresh = RefreshToken.for_user(user)
            return Response({
                "access": str(refresh.access_token),
                "refresh": str(refresh),
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)