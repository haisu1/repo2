from rest_framework import serializers
from .models import IngredientCategory, Ingredient


class IngredientCategorySerializer(serializers.ModelSerializer):
    """食材分类序列化器"""
    class Meta:
        model = IngredientCategory
        fields = ['id', 'name', 'parent', 'icon']


class IngredientSerializer(serializers.ModelSerializer):
    """食材序列化器"""
    category = serializers.StringRelatedField(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=IngredientCategory.objects.all(),
        source='category',
        write_only=True,
        required=False
    )
    
    class Meta:
        model = Ingredient
        fields = [
            'id', 'name', 'category', 'category_id', 'unit',
            'calories', 'protein', 'fat', 'carbohydrates', 'fiber',
            'price_per_unit', 'shelf_life', 'storage_tips', 'image',
            'created_at', 'updated_at'
        ]
