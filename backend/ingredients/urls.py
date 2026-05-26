from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IngredientCategoryViewSet, IngredientViewSet

router = DefaultRouter()
router.register(r'categories', IngredientCategoryViewSet)
router.register(r'', IngredientViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
