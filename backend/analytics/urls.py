from django.urls import path
from . import views
from .analytics_views import dashboard_stats, nutrition_summary, budget_overview

urlpatterns = [
    path('waste-logs/', views.WasteLogViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('waste-logs/<int:pk>/', views.WasteLogViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('waste-logs/stats/', views.WasteLogViewSet.as_view({'get': 'stats'})),
    path('waste-logs/trends/', views.WasteLogViewSet.as_view({'get': 'trends'})),
    
    # 分析端点
    path('dashboard/', dashboard_stats),
    path('nutrition-summary/', nutrition_summary),
    path('budget-overview/', budget_overview),
]
