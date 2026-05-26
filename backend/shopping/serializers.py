from rest_framework import serializers
from .models import ShoppingList, ShoppingItem
from ingredients.serializers import IngredientSerializer


class ShoppingItemSerializer(serializers.ModelSerializer):
    """采购项序列化器"""
    ingredient = IngredientSerializer(read_only=True)
    ingredient_id = serializers.PrimaryKeyRelatedField(
        queryset='ingredients.Ingredient.objects.all()',
        source='ingredient',
        write_only=True
    )
    
    class Meta:
        model = ShoppingItem
        fields = [
            'id', 'shopping_list', 'ingredient', 'ingredient_id',
            'quantity', 'unit', 'estimated_price', 'actual_price',
            'purchased', 'notes'
        ]


class ShoppingListSerializer(serializers.ModelSerializer):
    """采购清单序列化器"""
    items = ShoppingItemSerializer(many=True, read_only=True)
    progress = serializers.SerializerMethodField()
    
    class Meta:
        model = ShoppingList
        fields = [
            'id', 'title', 'notes', 'status', 'budget',
            'estimated_total', 'actual_total', 'items', 'progress',
            'created_at', 'completed_at'
        ]
    
    def get_progress(self, obj):
        total = obj.items.count()
        purchased = obj.items.filter(purchased=True).count()
        return {
            'total': total,
            'purchased': purchased,
            'percentage': (purchased / total * 100) if total > 0 else 0
        }


class ShoppingListCreateSerializer(serializers.ModelSerializer):
    """采购清单创建序列化器"""
    items = ShoppingItemSerializer(many=True, write_only=True, required=False)
    
    class Meta:
        model = ShoppingList
        fields = ['title', 'notes', 'budget', 'items']
    
    def create(self, validated_data):
        items_data = validated_data.pop('items', [])
        shopping_list = ShoppingList.objects.create(**validated_data)
        
        for item_data in items_data:
            ShoppingItem.objects.create(shopping_list=shopping_list, **item_data)
        
        shopping_list.calculate_totals()
        return shopping_list
