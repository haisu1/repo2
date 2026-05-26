from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import InventoryItem
from .serializers import InventoryItemSerializer


class InventoryItemViewSet(viewsets.ModelViewSet):
    """库存项目视图集"""
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['storage_location', 'ingredient']
    search_fields = ['ingredient__name']
    ordering_fields = ['expiry_date', 'purchase_date', 'created_at']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # 过滤过期/未过期
        expired = self.request.query_params.get('expired')
        if expired == 'true':
            queryset = queryset.filter(expiry_date__lt=timezone.now().date())
        elif expired == 'false':
            queryset = queryset.filter(expiry_date__gte=timezone.now().date())
        
        # 过滤即将过期 (3 天内)
        expiring_soon = self.request.query_params.get('expiring_soon')
        if expiring_soon:
            days = int(expiring_soon)
            soon_date = timezone.now().date() + timezone.timedelta(days=days)
            queryset = queryset.filter(
                expiry_date__gte=timezone.now().date(),
                expiry_date__lte=soon_date
            )
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def expiring(self, request):
        """获取即将过期的库存"""
        days = int(request.query_params.get('days', 3))
        soon_date = timezone.now().date() + timezone.timedelta(days=days)
        expiring = InventoryItem.objects.filter(
            expiry_date__gte=timezone.now().date(),
            expiry_date__lte=soon_date
        )
        serializer = self.get_serializer(expiring, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def expired(self, request):
        """获取已过期的库存"""
        expired = InventoryItem.objects.filter(expiry_date__lt=timezone.now().date())
        serializer = self.get_serializer(expired, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """库存汇总"""
        from django.db.models import Sum, Count
        
        # 按存储位置统计
        by_location = InventoryItem.objects.values('storage_location').annotate(
            count=Count('id'),
            total_quantity=Sum('quantity')
        )
        
        # 即将过期数量
        soon_date = timezone.now().date() + timezone.timedelta(days=3)
        expiring_count = InventoryItem.objects.filter(
            expiry_date__gte=timezone.now().date(),
            expiry_date__lte=soon_date
        ).count()
        
        # 已过期数量
        expired_count = InventoryItem.objects.filter(
            expiry_date__lt=timezone.now().date()
        ).count()
        
        return Response({
            'by_location': by_location,
            'expiring_soon': expiring_count,
            'expired': expired_count,
            'total_items': InventoryItem.objects.count()
        })
