from rest_framework import serializers
from .models import Category, Recipe, RecipeIngredient, Step
from ingredients.models import Ingredient


class CategorySerializer(serializers.ModelSerializer):
    """分类序列化器"""
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'icon', 'created_at']


class IngredientSimpleSerializer(serializers.ModelSerializer):
    """食材简单序列化器"""
    class Meta:
        model = Ingredient
        fields = ['id', 'name', 'unit', 'category']


class RecipeIngredientSerializer(serializers.ModelSerializer):
    """菜谱食材序列化器"""
    ingredient = IngredientSimpleSerializer(read_only=True)
    ingredient_id = serializers.PrimaryKeyRelatedField(
        queryset=Ingredient.objects.all(),
        source='ingredient',
        write_only=True
    )
    
    class Meta:
        model = RecipeIngredient
        fields = ['id', 'ingredient', 'ingredient_id', 'quantity', 'unit', 'notes']


class StepSerializer(serializers.ModelSerializer):
    """步骤序列化器"""
    class Meta:
        model = Step
        fields = ['id', 'order', 'description', 'image']


class RecipeSerializer(serializers.ModelSerializer):
    """菜谱序列化器"""
    category = serializers.StringRelatedField(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False
    )
    recipe_ingredients = RecipeIngredientSerializer(many=True, read_only=True)
    steps = StepSerializer(many=True, read_only=True)
    
    class Meta:
        model = Recipe
        fields = [
            'id', 'name', 'description', 'category', 'category_id',
            'difficulty', 'prep_time', 'cook_time', 'servings',
            'calories', 'protein', 'fat', 'carbohydrates',
            'image', 'is_favorite', 'recipe_ingredients', 'steps',
            'created_at', 'updated_at'
        ]


class RecipeCreateSerializer(serializers.ModelSerializer):
    """菜谱创建序列化器"""
    recipe_ingredients = RecipeIngredientSerializer(many=True, write_only=True)
    steps = StepSerializer(many=True, write_only=True)
    
    class Meta:
        model = Recipe
        fields = [
            'name', 'description', 'category_id', 'difficulty',
            'prep_time', 'cook_time', 'servings', 'recipe_ingredients', 'steps'
        ]
    
    def create(self, validated_data):
        ingredients_data = validated_data.pop('recipe_ingredients', [])
        steps_data = validated_data.pop('steps', [])
        
        recipe = Recipe.objects.create(**validated_data)
        
        for ing_data in ingredients_data:
            RecipeIngredient.objects.create(recipe=recipe, **ing_data)
        
        for step_data in steps_data:
            Step.objects.create(recipe=recipe, **step_data)
        
        # 计算营养信息
        from nutrition.calculator import calculate_recipe_nutrition
        calculate_recipe_nutrition(recipe)
        
        return recipe
