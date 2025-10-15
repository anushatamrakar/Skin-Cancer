from rest_framework.views import APIView
from core.permission import LoginRequiredPermission
from history.models import PredictionHistory
from history.serializers import PredictionHistorySerializer
from rest_framework.response import Response
# Create your views here.
class UserPredictionHistoryView(APIView):
    permission_classes = [LoginRequiredPermission]

    def get(self, request, *args, **kwargs):
        predictions = PredictionHistory.objects.filter(user=request.user).order_by("-created_at")
        serializer = PredictionHistorySerializer(predictions, many=True)
        return Response(serializer.data)
