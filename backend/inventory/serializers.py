from rest_framework import serializers
from .models import InventoryItem
from ingredients.serializers import IngredientSerializer


class InventoryItemSerializer(serializers.ModelSerializer):
    """库存项目序列化器"""
    ingredient = IngredientSerializer(read_only=True)
    ingredient_id = serializers.PrimaryKeyRelatedField(
        queryset='ingredients.Ingredient.objects.all()',
        source='ingredient',
        write_only=True
    )
    is_expired = serializers.ReadOnlyField()
    days_until_expiry = serializers.ReadOnlyField()
    
    class Meta:
        model = InventoryItem
        fields = [
            'id', 'ingredient', 'ingredient_id', 'quantity', 'unit',
            'purchase_date', 'expiry_date', 'storage_location', 'notes',
            'is_expired', 'days_until_expiry', 'created_at', 'updated_at'
        ]
