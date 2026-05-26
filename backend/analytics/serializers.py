from rest_framework import serializers
from .models import WasteLog
from ingredients.serializers import IngredientSerializer


class WasteLogSerializer(serializers.ModelSerializer):
    """浪费记录序列化器"""
    ingredient = IngredientSerializer(read_only=True)
    ingredient_id = serializers.PrimaryKeyRelatedField(
        queryset='ingredients.Ingredient.objects.all()',
        source='ingredient',
        write_only=True
    )
    reason_display = serializers.CharField(source='get_reason_display', read_only=True)
    
    class Meta:
        model = WasteLog
        fields = [
            'id', 'ingredient', 'ingredient_id', 'quantity', 'unit',
            'reason', 'reason_display', 'notes', 'waste_date', 'cost', 'created_at'
        ]
