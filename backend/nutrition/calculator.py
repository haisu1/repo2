"""
营养计算器
基于食材营养信息计算菜谱的总营养值
"""


def calculate_recipe_nutrition(recipe):
    """
    计算菜谱的营养信息
    
    :param recipe: Recipe 实例
    """
    total_calories = 0
    total_protein = 0
    total_fat = 0
    total_carbs = 0
    
    # 遍历所有菜谱食材
    for recipe_ingredient in recipe.recipe_ingredients.all():
        ingredient = recipe_ingredient.ingredient
        quantity = recipe_ingredient.quantity
        
        # 计算该食材的营养贡献 (按比例)
        # 假设食材营养信息是每 100g 的
        factor = quantity / 100.0
        
        total_calories += ingredient.calories * factor
        total_protein += ingredient.protein * factor
        total_fat += ingredient.fat * factor
        total_carbs += ingredient.carbohydrates * factor
    
    # 更新菜谱营养信息
    recipe.calories = round(total_calories, 2)
    recipe.protein = round(total_protein, 2)
    recipe.fat = round(total_fat, 2)
    recipe.carbohydrates = round(total_carbs, 2)
    recipe.save()
    
    return {
        'calories': recipe.calories,
        'protein': recipe.protein,
        'fat': recipe.fat,
        'carbohydrates': recipe.carbohydrates
    }
