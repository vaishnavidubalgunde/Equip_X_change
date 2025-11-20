from rest_framework.routers import DefaultRouter

from .views import BookingViewSet, ReviewViewSet

app_name = "bookings"

router = DefaultRouter()
router.register("", BookingViewSet, basename="booking")
router.register("reviews", ReviewViewSet, basename="review")

urlpatterns = router.urls
