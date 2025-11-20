from django.urls import path

from .views import PredictHealthView

app_name = "ai_health"

urlpatterns = [
    path("predict/", PredictHealthView.as_view(), name="predict"),
]
