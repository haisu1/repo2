from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import IngredientCategory, Ingredient
from .serializers import IngredientCategorySerializer, IngredientSerializer


class IngredientCategoryViewSet(viewsets.ModelViewSet):
    """食材分类视图集"""
    queryset = IngredientCategory.objects.all()
    serializer_class = IngredientCategorySerializer


class IngredientViewSet(viewsets.ModelViewSet):
    """食材视图集"""
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['name']
    ordering_fields = ['name', 'calories', 'price_per_unit']
    
    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """按分类获取食材"""
        category_id = request.query_params.get('category_id')
        if category_id:
            ingredients = Ingredient.objects.filter(category_id=category_id)
        else:
            ingredients = Ingredient.objects.all()
        
        # 按分类分组
        result = {}
        for ing in ingredients:
            cat_name = ing.category.name if ing.category else '其他'
            if cat_name not in result:
                result[cat_name] = []
            result[cat_name].append(IngredientSerializer(ing).data)
        
        return Response(result)
