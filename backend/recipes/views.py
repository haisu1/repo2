from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Recipe
from .serializers import (
    CategorySerializer, RecipeSerializer, RecipeCreateSerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    """分类视图集"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class RecipeViewSet(viewsets.ModelViewSet):
    """菜谱视图集"""
    queryset = Recipe.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'difficulty', 'is_favorite']
    search_fields = ['name', 'description']
    ordering_fields = ['created_at', 'name', 'prep_time', 'cook_time']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return RecipeCreateSerializer
        return RecipeSerializer
    
    @action(detail=False, methods=['get'])
    def favorites(self, request):
        """获取收藏的菜谱"""
        favorites = self.get_queryset().filter(is_favorite=True)
        serializer = self.get_serializer(favorites, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def toggle_favorite(self, request, pk=None):
        """切换收藏状态"""
        recipe = self.get_object()
        recipe.is_favorite = not recipe.is_favorite
        recipe.save()
        return Response({'is_favorite': recipe.is_favorite})
    
    @action(detail=False, methods=['get'])
    def random(self, request):
        """随机推荐菜谱"""
        import random
        recipes = list(self.get_queryset()[:20])
        if recipes:
            recipe = random.choice(recipes)
            serializer = self.get_serializer(recipe)
            return Response(serializer.data)
        return Response([])
