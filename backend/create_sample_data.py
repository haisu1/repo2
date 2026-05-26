#!/usr/bin/env python
"""
创建示例数据
"""
import os
import django
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from recipes.models import Category, Recipe, RecipeIngredient, Step
from ingredients.models import Ingredient, IngredientCategory
from inventory.models import InventoryItem
from menu.models import WeeklyMenu, DayMenu
from shopping.models import ShoppingList, ShoppingItem
from analytics.models import WasteLog

print('开始创建示例数据...')

# 获取分类
categories = {cat.name: cat for cat in Category.objects.all()}
ingredients = {ing.name: ing for ing in Ingredient.objects.all()}

# 创建示例菜谱
recipes_data = [
    {
        'name': '番茄炒蛋',
        'description': '经典家常菜，酸甜可口，营养丰富。适合新手学习，是家庭餐桌上的常客。',
        'category': '中式菜肴',
        'difficulty': 'easy',
        'prep_time': 10,
        'cook_time': 15,
        'servings': 3,
        'ingredients': [
            {'name': '西红柿', 'quantity': 300, 'unit': 'g'},
            {'name': '鸡蛋', 'quantity': 3, 'unit': '个'},
            {'name': '盐', 'quantity': 3, 'unit': 'g'},
            {'name': '食用油', 'quantity': 20, 'unit': 'ml'},
        ],
        'steps': [
            {'order': 1, 'description': '西红柿洗净切块，鸡蛋打散备用'},
            {'order': 2, 'description': '锅中倒油，油热后倒入蛋液，快速翻炒至凝固盛出'},
            {'order': 3, 'description': '锅中再倒少许油，放入西红柿翻炒出汁'},
            {'order': 4, 'description': '加入炒好的鸡蛋，加盐调味，翻炒均匀即可'},
        ]
    },
    {
        'name': '红烧肉',
        'description': '传统名菜，色泽红亮，肥而不腻。选用五花肉，慢火炖煮，入口即化。',
        'category': '中式菜肴',
        'difficulty': 'medium',
        'prep_time': 20,
        'cook_time': 90,
        'servings': 4,
        'ingredients': [
            {'name': '猪肉', 'quantity': 500, 'unit': 'g'},
            {'name': '酱油', 'quantity': 30, 'unit': 'ml'},
            {'name': '糖', 'quantity': 20, 'unit': 'g'},
            {'name': '生姜', 'quantity': 10, 'unit': 'g'},
            {'name': '大蒜', 'quantity': 5, 'unit': 'g'},
        ],
        'steps': [
            {'order': 1, 'description': '五花肉切块，冷水下锅焯水去血沫'},
            {'order': 2, 'description': '锅中放少许油，加糖炒糖色'},
            {'order': 3, 'description': '放入肉块翻炒上色，加入酱油、姜蒜'},
            {'order': 4, 'description': '加水没过肉块，大火烧开转小火炖90分钟'},
            {'order': 5, 'description': '大火收汁至浓稠即可'},
        ]
    },
    {
        'name': '清蒸鱼',
        'description': '保持鱼肉鲜美，清淡健康。适合追求健康饮食的家庭。',
        'category': '中式菜肴',
        'difficulty': 'medium',
        'prep_time': 15,
        'cook_time': 20,
        'servings': 3,
        'ingredients': [
            {'name': '鱼', 'quantity': 500, 'unit': 'g'},
            {'name': '生姜', 'quantity': 15, 'unit': 'g'},
            {'name': '酱油', 'quantity': 20, 'unit': 'ml'},
            {'name': '食用油', 'quantity': 30, 'unit': 'ml'},
        ],
        'steps': [
            {'order': 1, 'description': '鱼洗净，在鱼身两侧划几刀'},
            {'order': 2, 'description': '鱼身铺上姜丝，放入蒸锅'},
            {'order': 3, 'description': '大火蒸15-20分钟至熟透'},
            {'order': 4, 'description': '取出淋上酱油，浇上热油即可'},
        ]
    },
    {
        'name': '土豆炖牛肉',
        'description': '营养丰富，汤汁浓郁。牛肉软烂，土豆绵糯，是冬季暖身佳品。',
        'category': '中式菜肴',
        'difficulty': 'medium',
        'prep_time': 20,
        'cook_time': 120,
        'servings': 4,
        'ingredients': [
            {'name': '牛肉', 'quantity': 400, 'unit': 'g'},
            {'name': '土豆', 'quantity': 300, 'unit': 'g'},
            {'name': '胡萝卜', 'quantity': 100, 'unit': 'g'},
            {'name': '洋葱', 'quantity': 50, 'unit': 'g'},
            {'name': '酱油', 'quantity': 25, 'unit': 'ml'},
        ],
        'steps': [
            {'order': 1, 'description': '牛肉切块焯水，土豆胡萝卜切块'},
            {'order': 2, 'description': '锅中放油，炒香洋葱'},
            {'order': 3, 'description': '放入牛肉翻炒，加酱油上色'},
            {'order': 4, 'description': '加水没过食材，大火烧开转小火炖90分钟'},
            {'order': 5, 'description': '加入土豆胡萝卜，继续炖30分钟'},
        ]
    },
    {
        'name': '宫保鸡丁',
        'description': '川菜经典，麻辣鲜香。鸡肉嫩滑，花生酥脆，口感丰富。',
        'category': '中式菜肴',
        'difficulty': 'medium',
        'prep_time': 15,
        'cook_time': 10,
        'servings': 3,
        'ingredients': [
            {'name': '鸡肉', 'quantity': 300, 'unit': 'g'},
            {'name': '胡萝卜', 'quantity': 50, 'unit': 'g'},
            {'name': '酱油', 'quantity': 15, 'unit': 'ml'},
            {'name': '糖', 'quantity': 10, 'unit': 'g'},
        ],
        'steps': [
            {'order': 1, 'description': '鸡肉切丁，用料酒、盐、淀粉腌制'},
            {'order': 2, 'description': '胡萝卜切丁，准备花生米'},
            {'order': 3, 'description': '调制酱汁：酱油、糖、醋、淀粉水'},
            {'order': 4, 'description': '锅中放油，炒熟鸡丁盛出'},
            {'order': 5, 'description': '炒香胡萝卜，倒入鸡丁和酱汁，快速翻炒'},
        ]
    },
    {
        'name': '麻婆豆腐',
        'description': '川菜名品，麻辣鲜香烫。豆腐嫩滑，肉末酥香，是下饭神器。',
        'category': '中式菜肴',
        'difficulty': 'easy',
        'prep_time': 10,
        'cook_time': 15,
        'servings': 3,
        'ingredients': [
            {'name': '豆腐', 'quantity': 400, 'unit': 'g'},
            {'name': '猪肉', 'quantity': 100, 'unit': 'g'},
            {'name': '酱油', 'quantity': 10, 'unit': 'ml'},
            {'name': '食用油', 'quantity': 20, 'unit': 'ml'},
        ],
        'steps': [
            {'order': 1, 'description': '豆腐切块，用盐水焯烫'},
            {'order': 2, 'description': '猪肉剁成肉末'},
            {'order': 3, 'description': '锅中放油，炒香肉末'},
            {'order': 4, 'description': '加入豆瓣酱炒出红油'},
            {'order': 5, 'description': '加水烧开，放入豆腐炖煮'},
            {'order': 6, 'description': '勾芡收汁，撒上葱花即可'},
        ]
    },
]

for recipe_data in recipes_data:
    cat_name = recipe_data.pop('category')
    ing_list = recipe_data.pop('ingredients')
    step_list = recipe_data.pop('steps')
    
    recipe, created = Recipe.objects.get_or_create(
        name=recipe_data['name'],
        defaults={
            'description': recipe_data['description'],
            'category': categories.get(cat_name),
            'difficulty': recipe_data['difficulty'],
            'prep_time': recipe_data['prep_time'],
            'cook_time': recipe_data['cook_time'],
            'servings': recipe_data['servings'],
        }
    )
    
    if created:
        print(f'  ✓ 创建菜谱：{recipe.name}')
        
        # 添加食材
        for ing_data in ing_list:
            ing = ingredients.get(ing_data['name'])
            if ing:
                RecipeIngredient.objects.create(
                    recipe=recipe,
                    ingredient=ing,
                    quantity=ing_data['quantity'],
                    unit=ing_data['unit']
                )
        
        # 添加步骤
        for step_data in step_list:
            Step.objects.create(
                recipe=recipe,
                order=step_data['order'],
                description=step_data['description']
            )
        
        # 计算营养信息
        from nutrition.calculator import calculate_recipe_nutrition
        calculate_recipe_nutrition(recipe)

# 创建示例库存
print('\n创建示例库存...')
inventory_data = [
    {'ingredient': '西红柿', 'quantity': 500, 'unit': 'g', 'storage_location': 'fridge', 'days_to_expiry': 5},
    {'ingredient': '鸡蛋', 'quantity': 20, 'unit': '个', 'storage_location': 'fridge', 'days_to_expiry': 14},
    {'ingredient': '土豆', 'quantity': 1000, 'unit': 'g', 'storage_location': 'pantry', 'days_to_expiry': 30},
    {'ingredient': '猪肉', 'quantity': 300, 'unit': 'g', 'storage_location': 'freezer', 'days_to_expiry': 90},
    {'ingredient': '牛肉', 'quantity': 400, 'unit': 'g', 'storage_location': 'freezer', 'days_to_expiry': 90},
    {'ingredient': '鸡肉', 'quantity': 500, 'unit': 'g', 'storage_location': 'fridge', 'days_to_expiry': 3},
    {'ingredient': '鱼', 'quantity': 600, 'unit': 'g', 'storage_location': 'freezer', 'days_to_expiry': 60},
    {'ingredient': '牛奶', 'quantity': 1000, 'unit': 'ml', 'storage_location': 'fridge', 'days_to_expiry': 7},
    {'ingredient': '大米', 'quantity': 5000, 'unit': 'g', 'storage_location': 'pantry', 'days_to_expiry': 180},
    {'ingredient': '食用油', 'quantity': 1000, 'unit': 'ml', 'storage_location': 'pantry', 'days_to_expiry': 365},
]

for inv_data in inventory_data:
    ing_name = inv_data.pop('ingredient')
    days = inv_data.pop('days_to_expiry')
    ing = ingredients.get(ing_name)
    
    if ing:
        inv, created = InventoryItem.objects.get_or_create(
            ingredient=ing,
            defaults={
                'quantity': inv_data['quantity'],
                'unit': inv_data['unit'],
                'storage_location': inv_data['storage_location'],
                'purchase_date': timezone.now().date(),
                'expiry_date': timezone.now().date() + timedelta(days=days),
            }
        )
        if created:
            print(f'  ✓ 添加库存：{ing_name}')

# 创建本周菜单
print('\n创建本周菜单...')
current_week = timezone.now().isocalendar()[1]
current_year = timezone.now().year

weekly_menu, created = WeeklyMenu.objects.get_or_create(
    year=current_year,
    week=current_week
)

if created:
    print(f'  ✓ 创建本周菜单：{current_year}年第{current_week}周')
    
    # 为本周添加一些菜单项
    recipes_list = list(Recipe.objects.all()[:3])
    if recipes_list:
        for day in range(7):
            for meal_type in ['breakfast', 'lunch', 'dinner']:
                DayMenu.objects.create(
                    weekly_menu=weekly_menu,
                    day_of_week=day,
                    meal_type=meal_type,
                    recipe=recipes_list[day % len(recipes_list)] if recipes_list else None
                )

# 创建示例采购清单
print('\n创建示例采购清单...')
shopping_list, created = ShoppingList.objects.get_or_create(
    title='本周采购清单',
    defaults={
        'budget': 300,
        'status': 'pending',
    }
)

if created:
    print(f'  ✓ 创建采购清单：{shopping_list.title}')
    
    # 添加采购项
    shopping_items = [
        {'ingredient': '西红柿', 'quantity': 500, 'unit': 'g'},
        {'ingredient': '青菜', 'quantity': 300, 'unit': 'g'},
        {'ingredient': '胡萝卜', 'quantity': 200, 'unit': 'g'},
        {'ingredient': '洋葱', 'quantity': 150, 'unit': 'g'},
        {'ingredient': '虾', 'quantity': 300, 'unit': 'g'},
    ]
    
    for item_data in shopping_items:
        ing_name = item_data.pop('ingredient')
        ing = ingredients.get(ing_name)
        if ing:
            ShoppingItem.objects.create(
                shopping_list=shopping_list,
                ingredient=ing,
                estimated_price=ing.price_per_unit,
                **item_data
            )

# 创建示例浪费记录
print('\n创建示例浪费记录...')
waste_data = [
    {'ingredient': '青菜', 'quantity': 100, 'unit': 'g', 'reason': 'expired'},
    {'ingredient': '牛奶', 'quantity': 200, 'unit': 'ml', 'reason': 'expired'},
]

for waste_item in waste_data:
    ing_name = waste_item.pop('ingredient')
    ing = ingredients.get(ing_name)
    if ing:
        WasteLog.objects.get_or_create(
            ingredient=ing,
            waste_date=timezone.now().date() - timedelta(days=5),
            defaults=waste_item
        )

print('\n✅ 示例数据创建完成!')
print(f'\n数据统计：')
print(f'  - 菜谱：{Recipe.objects.count()} 道')
print(f'  - 食材：{Ingredient.objects.count()} 种')
print(f'  - 库存：{InventoryItem.objects.count()} 项')
print(f'  - 菜单：{WeeklyMenu.objects.count()} 周')
print(f'  - 采购清单：{ShoppingList.objects.count()} 个')
