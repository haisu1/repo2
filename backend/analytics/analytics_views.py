from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Sum, Count, Avg, F
from recipes.models import Recipe
from inventory.models import InventoryItem
from shopping.models import ShoppingList
from analytics.models import WasteLog


@api_view(['GET'])
def dashboard_stats(request):
    """仪表盘统计数据"""
    # 菜谱统计
    recipe_count = Recipe.objects.count()
    favorite_count = Recipe.objects.filter(is_favorite=True).count()
    
    # 库存统计
    inventory_count = InventoryItem.objects.count()
    expiring_soon = InventoryItem.objects.filter(
        expiry_date__gte=timezone.now().date(),
        expiry_date__lte=timezone.now().date() + timezone.timedelta(days=3)
    ).count()
    expired = InventoryItem.objects.filter(
        expiry_date__lt=timezone.now().date()
    ).count()
    
    # 采购统计
    active_lists = ShoppingList.objects.filter(
        status__in=['pending', 'in_progress']
    ).count()
    monthly_spending = ShoppingList.objects.filter(
        created_at__month=timezone.now().month,
        status='completed'
    ).aggregate(total=Sum('actual_total'))['total'] or 0
    
    # 浪费统计
    monthly_waste = WasteLog.objects.filter(
        waste_date__month=timezone.now().month
    ).aggregate(total=Sum('cost'))['total'] or 0
    
    return Response({
        'recipes': {
            'total': recipe_count,
            'favorites': favorite_count
        },
        'inventory': {
            'total': inventory_count,
            'expiring_soon': expiring_soon,
            'expired': expired
        },
        'shopping': {
            'active_lists': active_lists,
            'monthly_spending': monthly_spending
        },
        'waste': {
            'monthly_cost': monthly_waste
        }
    })


@api_view(['GET'])
def nutrition_summary(request):
    """营养总结"""
    from django.db.models import Avg
    
    # 菜谱营养平均
    avg_nutrition = Recipe.objects.aggregate(
        avg_calories=Avg('calories'),
        avg_protein=Avg('protein'),
        avg_fat=Avg('fat'),
        avg_carbs=Avg('carbohydrates')
    )
    
    # 本周菜单营养统计
    from menu.models import DayMenu
    from datetime import timedelta
    
    week_ago = timezone.now() - timedelta(days=7)
    
    return Response({
        'recipe_averages': avg_nutrition,
        'description': '每道菜谱的平均营养值'
    })


@api_view(['GET'])
def budget_overview(request):
    """预算概览"""
    # 本月预算和实际花费
    this_month = timezone.now().month
    this_year = timezone.now().year
    
    lists = ShoppingList.objects.filter(
        created_at__year=this_year,
        created_at__month=this_month
    )
    
    total_budget = lists.aggregate(total=Sum('budget'))['total'] or 0
    total_actual = lists.aggregate(total=Sum('actual_total'))['total'] or 0
    
    # 按状态统计
    by_status = lists.values('status').annotate(
        count=Count('id'),
        total_budget=Sum('budget'),
        total_actual=Sum('actual_total')
    )
    
    return Response({
        'period': f'{this_year}年{this_month}月',
        'total_budget': total_budget,
        'total_actual': total_actual,
        'remaining': total_budget - total_actual,
        'usage_percentage': (total_actual / total_budget * 100) if total_budget > 0 else 0,
        'by_status': by_status
    })
