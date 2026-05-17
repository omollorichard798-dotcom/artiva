from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Notification


class MyNotificationsView(APIView):

    def get(self, request):

        notifications = Notification.objects.filter(user=request.user).order_by('-created_at')

        return Response([
            {
                "message": n.message,
                "type": n.type,
                "is_read": n.is_read,
                "created_at": n.created_at
            }
            for n in notifications
        ])