from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Sum, Count, Avg, Q
from datetime import timedelta
from .models import WasteLog
from .serializers import WasteLogSerializer


class WasteLogViewSet(viewsets.ModelViewSet):
    """浪费记录视图集"""
    queryset = WasteLog.objects.all()
    serializer_class = WasteLogSerializer
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """浪费统计"""
        # 本月浪费统计
        this_month = timezone.now().month
        this_year = timezone.now().year
        
        monthly_waste = WasteLog.objects.filter(
            waste_date__year=this_year,
            waste_date__month=this_month
        )
        
        # 按原因统计
        by_reason = monthly_waste.values('reason').annotate(
            count=Count('id'),
            total_cost=Sum('cost')
        )
        
        # 按食材统计
        by_ingredient = monthly_waste.values(
            'ingredient__name', 'ingredient__id'
        ).annotate(
            count=Count('id'),
            total_quantity=Sum('quantity'),
            total_cost=Sum('cost')
        ).order_by('-total_cost')[:10]
        
        # 总成本
        total_cost = monthly_waste.aggregate(total=Sum('cost'))['total'] or 0
        
        # 上月对比
        last_month_date = timezone.now() - timedelta(days=30)
        last_month_cost = WasteLog.objects.filter(
            waste_date__gte=last_month_date,
            waste_date__lt=timezone.now() - timedelta(days=timezone.now().day)
        ).aggregate(total=Sum('cost'))['total'] or 0
        
        return Response({
            'period': f'{this_year}年{this_month}月',
            'total_cost': total_cost,
            'last_month_cost': last_month_cost,
            'change_percentage': ((total_cost - last_month_cost) / last_month_cost * 100) if last_month_cost > 0 else 0,
            'by_reason': by_reason,
            'top_wasted_ingredients': by_ingredient,
            'total_items': monthly_waste.count()
        })
    
    @action(detail=False, methods=['get'])
    def trends(self, request):
        """浪费趋势"""
        # 获取最近 6 个月的数据
        six_months_ago = timezone.now() - timedelta(days=180)
        
        trends = WasteLog.objects.filter(
            waste_date__gte=six_months_ago
        ).extra(
            select={'month': 'strftime("%%Y-%%m", waste_date)'}
        ).values('month').annotate(
            count=Count('id'),
            total_cost=Sum('cost')
        ).order_by('month')
        
        return Response(list(trends))
