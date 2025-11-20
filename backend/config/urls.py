from django.urls import path, include
from django.shortcuts import redirect
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Health Check Endpoint
@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(_request):
    return Response({"status": "ok"})

@api_view(["GET"])
@permission_classes([AllowAny])
def root_view(request):
    return redirect("api/health/")

urlpatterns = [
    path("", root_view, name="root"),
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="health-check"),

    # ---------------- Authentication (JWT) ----------------
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/", include(("users.urls", "users"), namespace="users")),

    # ---------------- Core Apps ----------------
    path("api/listings/", include(("listings.urls", "listings"), namespace="listings")),
    path("api/bookings/", include(("bookings.urls", "bookings"), namespace="bookings")),
    path("api/payments/", include(("payments.urls", "payments"), namespace="payments")),
    path("api/ai/", include(("ai_health.urls", "ai_health"), namespace="ai_health")),
    path("api/sustainability/", include(("sustainability.urls", "sustainability"), namespace="sustainability")),
    path("api/blockchain/", include(("blockchain_cert.urls", "blockchain_cert"), namespace="blockchain_cert")),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
