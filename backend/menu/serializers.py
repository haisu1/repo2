from rest_framework import serializers
from .models import WeeklyMenu, DayMenu
from recipes.serializers import RecipeSerializer


class DayMenuSerializer(serializers.ModelSerializer):
    """每日菜单序列化器"""
    recipe = RecipeSerializer(read_only=True)
    recipe_id = serializers.PrimaryKeyRelatedField(
        queryset='recipes.Recipe.objects.all()',
        source='recipe',
        write_only=True,
        required=False,
        allow_null=True
    )
    meal_type_display = serializers.CharField(source='get_meal_type_display', read_only=True)
    day_of_week_display = serializers.CharField(source='get_day_of_week_display', read_only=True)
    
    class Meta:
        model = DayMenu
        fields = [
            'id', 'weekly_menu', 'day_of_week', 'day_of_week_display',
            'meal_type', 'meal_type_display', 'recipe', 'recipe_id', 'notes'
        ]


class WeeklyMenuSerializer(serializers.ModelSerializer):
    """每周菜单序列化器"""
    day_menus = DayMenuSerializer(many=True, read_only=True)
    
    class Meta:
        model = WeeklyMenu
        fields = ['id', 'year', 'week', 'day_menus', 'shopping_list_generated', 'created_at', 'updated_at']


class WeeklyMenuCreateSerializer(serializers.ModelSerializer):
    """每周菜单创建序列化器"""
    day_menus = DayMenuSerializer(many=True, write_only=True, required=False)
    
    class Meta:
        model = WeeklyMenu
        fields = ['year', 'week', 'day_menus']
    
    def create(self, validated_data):
        day_menus_data = validated_data.pop('day_menus', [])
        weekly_menu = WeeklyMenu.objects.create(**validated_data)
        
        for day_menu_data in day_menus_data:
            DayMenu.objects.create(weekly_menu=weekly_menu, **day_menu_data)
        
        return weekly_menu
    
    def update(self, instance, validated_data):
        day_menus_data = validated_data.pop('day_menus', None)
        
        # 更新基本字段
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # 更新每日菜单
        if day_menus_data is not None:
            # 删除旧的
            instance.day_menus.all().delete()
            # 创建新的
            for day_menu_data in day_menus_data:
                DayMenu.objects.create(weekly_menu=instance, **day_menu_data)
        
        return instance
