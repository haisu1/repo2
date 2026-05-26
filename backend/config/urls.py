"""
URL configuration for Recipe Planner project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/recipes/', include('recipes.urls')),
    path('api/ingredients/', include('ingredients.urls')),
    path('api/inventory/', include('inventory.urls')),
    path('api/menu/', include('menu.urls')),
    path('api/shopping/', include('shopping.urls')),
    path('api/analytics/', include('analytics.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
