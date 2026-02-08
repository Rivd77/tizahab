from django.urls import path
from .views import GenerateDailyPlanAPIView

urlpatterns = [
    path("daily-plan/generate/", GenerateDailyPlanAPIView.as_view(), name="generate-daily-plan"),
]
