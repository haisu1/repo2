from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import datetime
from .models import WeeklyMenu, DayMenu
from .serializers import WeeklyMenuSerializer, WeeklyMenuCreateSerializer


class WeeklyMenuViewSet(viewsets.ModelViewSet):
    """每周菜单视图集"""
    queryset = WeeklyMenu.objects.all()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return WeeklyMenuCreateSerializer
        return WeeklyMenuSerializer
    
    @action(detail=False, methods=['get'])
    def current(self, request):
        """获取当前周的菜单"""
        current_week = timezone.now().isocalendar()[1]
        current_year = timezone.now().year
        
        weekly_menu, created = WeeklyMenu.objects.get_or_create(
            year=current_year,
            week=current_week
        )
        
        serializer = self.get_serializer(weekly_menu)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def week(self, request, year=None, week=None):
        """获取指定周的菜单"""
        if year is None or week is None:
            year = int(request.query_params.get('year', timezone.now().year))
            week = int(request.query_params.get('week', timezone.now().isocalendar()[1]))
        
        weekly_menu, created = WeeklyMenu.objects.get_or_create(
            year=year,
            week=week
        )
        
        serializer = self.get_serializer(weekly_menu)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def generate_shopping_list(self, request, pk=None):
        """生成采购清单"""
        from shopping.models import ShoppingList, ShoppingItem
        from shopping.serializers import ShoppingListSerializer
        
        weekly_menu = self.get_object()
        
        # 收集所有食材
        ingredient_counts = {}
        for day_menu in weekly_menu.day_menus.all():
            if day_menu.recipe:
                for recipe_ing in day_menu.recipe.recipe_ingredients.all():
                    key = recipe_ing.ingredient.id
                    if key not in ingredient_counts:
                        ingredient_counts[key] = {
                            'ingredient': recipe_ing.ingredient,
                            'quantity': 0,
                            'unit': recipe_ing.unit
                        }
                    ingredient_counts[key]['quantity'] += recipe_ing.quantity
        
        # 创建采购清单
        shopping_list = ShoppingList.objects.create(
            title=f"{weekly_menu.year}年第{weekly_menu.week}周采购清单",
            notes=f"从菜单自动生成"
        )
        
        # 添加采购项
        for ing_data in ingredient_counts.values():
            ShoppingItem.objects.create(
                shopping_list=shopping_list,
                ingredient=ing_data['ingredient'],
                quantity=ing_data['quantity'],
                unit=ing_data['unit'],
                estimated_price=ing_data['ingredient'].price_per_unit
            )
        
        # 标记已生成
        weekly_menu.shopping_list_generated = True
        weekly_menu.save()
        
        return Response({
            'message': '采购清单已生成',
            'shopping_list_id': shopping_list.id
        })
    
    @action(detail=True, methods=['post'])
    def update_day_menu(self, request, pk=None):
        """更新每日菜单"""
        from .models import DayMenu
        
        weekly_menu = self.get_object()
        day_of_week = request.data.get('day_of_week')
        meal_type = request.data.get('meal_type')
        recipe_id = request.data.get('recipe_id')
        
        if day_of_week is None or meal_type is None:
            return Response({'error': 'day_of_week and meal_type required'}, status=400)
        
        # 获取或创建DayMenu
        day_menu, created = DayMenu.objects.get_or_create(
            weekly_menu=weekly_menu,
            day_of_week=day_of_week,
            meal_type=meal_type,
            defaults={'recipe_id': recipe_id}
        )
        
        if not created:
            day_menu.recipe_id = recipe_id
            day_menu.save()
        
        return Response({'success': True, 'created': created})
