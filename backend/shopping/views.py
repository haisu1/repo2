from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Sum, F
from .models import ShoppingList, ShoppingItem
from .serializers import ShoppingListSerializer, ShoppingListCreateSerializer


class ShoppingListViewSet(viewsets.ModelViewSet):
    """采购清单视图集"""
    queryset = ShoppingList.objects.all()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ShoppingListCreateSerializer
        return ShoppingListSerializer
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """标记为完成"""
        shopping_list = self.get_object()
        shopping_list.status = 'completed'
        shopping_list.completed_at = timezone.now()
        shopping_list.save()
        return Response({'status': 'completed'})
    
    @action(detail=True, methods=['post'])
    def toggle_item(self, request, pk=None):
        """切换采购项状态"""
        item_id = request.data.get('item_id')
        if not item_id:
            return Response({'error': 'item_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            item = ShoppingItem.objects.get(id=item_id, shopping_list_id=pk)
            item.purchased = not item.purchased
            item.save()
            
            # 更新清单总价
            item.shopping_list.calculate_totals()
            
            return Response({'purchased': item.purchased})
        except ShoppingItem.DoesNotExist:
            return Response({'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """获取活跃的采购清单"""
        active_lists = self.get_queryset().filter(status__in=['pending', 'in_progress'])
        serializer = self.get_serializer(active_lists, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """采购统计"""
        from django.db.models import Count, Avg
        
        # 本月采购清单数量
        this_month = timezone.now().month
        this_year = timezone.now().year
        monthly_count = ShoppingList.objects.filter(
            created_at__year=this_year,
            created_at__month=this_month
        ).count()
        
        # 平均花费
        avg_spending = ShoppingList.objects.filter(
            status='completed'
        ).aggregate(avg=Sum('actual_total'))['avg'] or 0
        
        # 本月预算使用情况
        monthly_budget = ShoppingList.objects.filter(
            created_at__year=this_year,
            created_at__month=this_month
        ).aggregate(total=Sum('budget'))['total'] or 0
        
        monthly_actual = ShoppingList.objects.filter(
            created_at__year=this_year,
            created_at__month=this_month
        ).aggregate(total=Sum('actual_total'))['total'] or 0
        
        return Response({
            'monthly_lists': monthly_count,
            'avg_spending': avg_spending,
            'monthly_budget': monthly_budget,
            'monthly_actual': monthly_actual
        })
