from django.urls import path

from .views import GenerateCertificateView, VerifyCertificateView

app_name = "blockchain_cert"

urlpatterns = [
    path("generate/", GenerateCertificateView.as_view(), name="generate"),
    path("verify/<str:hash>/", VerifyCertificateView.as_view(), name="verify"),
]
