from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_profile(request):
    user = request.user
    # This JSON structure is what your DashboardPage 'userData' state expects
    return Response({
        "username": user.username,
        "points": user.points,
        "level": user.get_level_display(),  # Shows "Senior One" instead of "S1"
        "initials": user.username[:2].upper() if user.username else "ST"
    })