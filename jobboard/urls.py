from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from jobs.views import JobViewSet, JobApplicantsView
from users.views import RegisterView
from notifications.views import NotificationListView, NotificationMarkAllReadView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register(r"jobs", JobViewSet, basename="job")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/register/", RegisterView.as_view(), name="register"),
    path("api/auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/", include(router.urls)),
    path("api/jobs/<int:pk>/applications/", JobApplicantsView.as_view(), name="job-applicants"),
    path("api/notifications/", NotificationListView.as_view(), name="notifications"),
    path("api/notifications/read-all/", NotificationMarkAllReadView.as_view(), name="notifications-read-all"),
]
