#!/usr/bin/env python
"""
手动初始化数据脚本
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from ingredients.models import IngredientCategory, Ingredient
from recipes.models import Category
from django.contrib.auth.models import User

print('开始初始化基础数据...')

# 创建菜谱分类
recipe_categories = [
    {'name': '中式菜肴', 'icon': '🥢'},
    {'name': '西式菜肴', 'icon': '🍴'},
    {'name': '日韩料理', 'icon': '🍱'},
    {'name': '汤品', 'icon': '🍲'},
    {'name': '主食', 'icon': '🍚'},
    {'name': '甜点', 'icon': '🍰'},
    {'name': '饮品', 'icon': '🥤'},
    {'name': '沙拉', 'icon': '🥗'},
]

for cat_data in recipe_categories:
    cat, created = Category.objects.get_or_create(
        name=cat_data['name'],
        defaults={'icon': cat_data['icon']}
    )
    if created:
        print(f'  ✓ 创建菜谱分类：{cat.name}')

# 创建食材分类
ingredient_categories = {}
parent_categories = [
    {'name': '蔬菜', 'icon': '🥬'},
    {'name': '水果', 'icon': '🍎'},
    {'name': '肉类', 'icon': '🥩'},
    {'name': '海鲜', 'icon': '🐟'},
    {'name': '蛋奶', 'icon': '🥛'},
    {'name': '谷物', 'icon': '🌾'},
    {'name': '豆制品', 'icon': '🫘'},
    {'name': '调味品', 'icon': '🧂'},
]

for cat_data in parent_categories:
    cat, created = IngredientCategory.objects.get_or_create(
        name=cat_data['name'],
        defaults={'icon': cat_data['icon']}
    )
    ingredient_categories[cat_data['name']] = cat
    if created:
        print(f'  ✓ 创建食材分类：{cat.name}')

# 创建基础食材
ingredients = [
    {'name': '西红柿', 'category': '蔬菜', 'unit': 'g', 'calories': 18, 'protein': 0.9, 'fat': 0.2, 'carbs': 3.9, 'price': 0.005},
    {'name': '鸡蛋', 'category': '蔬菜', 'unit': 'g', 'calories': 155, 'protein': 13, 'fat': 11, 'carbs': 1.1, 'price': 0.02},
    {'name': '土豆', 'category': '蔬菜', 'unit': 'g', 'calories': 77, 'protein': 2, 'fat': 0.1, 'carbs': 17, 'price': 0.003},
    {'name': '青菜', 'category': '蔬菜', 'unit': 'g', 'calories': 23, 'protein': 2.5, 'fat': 0.4, 'carbs': 3.7, 'price': 0.004},
    {'name': '胡萝卜', 'category': '蔬菜', 'unit': 'g', 'calories': 41, 'protein': 0.9, 'fat': 0.2, 'carbs': 10, 'price': 0.004},
    {'name': '洋葱', 'category': '蔬菜', 'unit': 'g', 'calories': 40, 'protein': 1.1, 'fat': 0.1, 'carbs': 9, 'price': 0.003},
    {'name': '猪肉', 'category': '肉类', 'unit': 'g', 'calories': 250, 'protein': 26, 'fat': 14, 'carbs': 0, 'price': 0.03},
    {'name': '牛肉', 'category': '肉类', 'unit': 'g', 'calories': 250, 'protein': 26, 'fat': 15, 'carbs': 0, 'price': 0.05},
    {'name': '鸡肉', 'category': '肉类', 'unit': 'g', 'calories': 165, 'protein': 31, 'fat': 3.6, 'carbs': 0, 'price': 0.02},
    {'name': '鱼', 'category': '海鲜', 'unit': 'g', 'calories': 206, 'protein': 22, 'fat': 12, 'carbs': 0, 'price': 0.04},
    {'name': '虾', 'category': '海鲜', 'unit': 'g', 'calories': 100, 'protein': 24, 'fat': 0.3, 'carbs': 0.2, 'price': 0.06},
    {'name': '牛奶', 'category': '蛋奶', 'unit': 'ml', 'calories': 42, 'protein': 3.4, 'fat': 1, 'carbs': 5, 'price': 0.015},
    {'name': '豆腐', 'category': '豆制品', 'unit': 'g', 'calories': 76, 'protein': 8, 'fat': 4.8, 'carbs': 1.9, 'price': 0.01},
    {'name': '大米', 'category': '谷物', 'unit': 'g', 'calories': 130, 'protein': 2.7, 'fat': 0.3, 'carbs': 28, 'price': 0.005},
    {'name': '面粉', 'category': '谷物', 'unit': 'g', 'calories': 364, 'protein': 10, 'fat': 1, 'carbs': 76, 'price': 0.004},
    {'name': '盐', 'category': '调味品', 'unit': 'g', 'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'price': 0.001},
    {'name': '酱油', 'category': '调味品', 'unit': 'ml', 'calories': 53, 'protein': 8, 'fat': 0, 'carbs': 5, 'price': 0.01},
    {'name': '食用油', 'category': '调味品', 'unit': 'ml', 'calories': 884, 'protein': 0, 'fat': 100, 'carbs': 0, 'price': 0.015},
    {'name': '糖', 'category': '调味品', 'unit': 'g', 'calories': 387, 'protein': 0, 'fat': 0, 'carbs': 100, 'price': 0.005},
]

for ing_data in ingredients:
    cat_name = ing_data.pop('category')
    category = ingredient_categories.get(cat_name)
    
    ingredient, created = Ingredient.objects.get_or_create(
        name=ing_data['name'],
        defaults={
            'category': category,
            'unit': ing_data['unit'],
            'calories': ing_data['calories'],
            'protein': ing_data['protein'],
            'fat': ing_data['fat'],
            'carbohydrates': ing_data.get('carbs', 0),
            'price_per_unit': ing_data['price']
        }
    )
    if created:
        print(f'  ✓ 创建食材：{ingredient.name}')

# 创建测试用户
print('\n创建测试用户...')
admin, created = User.objects.get_or_create(username='admin')
if created:
    admin.set_password('admin123')
    admin.is_staff = True
    admin.is_superuser = True
    admin.save()
    print('  ✓ 创建管理员账号：admin / admin123')
else:
    print('  - 管理员账号已存在')

user, created = User.objects.get_or_create(username='user')
if created:
    user.set_password('user123')
    user.save()
    print('  ✓ 创建普通用户：user / user123')
else:
    print('  - 普通用户已存在')

print('\n✅ 数据初始化完成!')
