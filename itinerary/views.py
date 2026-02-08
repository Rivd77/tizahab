from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .services.daily_plan_service import generate_daily_plan


class GenerateDailyPlanAPIView(APIView):
    def post(self, request):
        user_preferences = request.data.get("preferences", {})
        events = request.data.get("events", [])

        daily_plan = generate_daily_plan(user_preferences, events)

        return Response(
            {"message": "Daily plan generated successfully.", "daily_plan": daily_plan},
            status=status.HTTP_200_OK,
        )
