from django.urls import path

from .views import ImpactSummaryView

app_name = "sustainability"

urlpatterns = [
    path("summary/", ImpactSummaryView.as_view(), name="summary"),
]
