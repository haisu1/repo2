from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WeeklyMenuViewSet

router = DefaultRouter()
router.register(r'weekly', WeeklyMenuViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
