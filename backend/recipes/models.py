from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    """菜谱分类"""
    name = models.CharField(max_length=100, verbose_name="分类名称")
    description = models.TextField(blank=True, verbose_name="描述")
    icon = models.CharField(max_length=50, blank=True, verbose_name="图标")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "分类"
        verbose_name_plural = "分类"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Recipe(models.Model):
    """菜谱"""
    DIFFICULTY_CHOICES = [
        ('easy', '简单'),
        ('medium', '中等'),
        ('hard', '困难'),
    ]
    
    name = models.CharField(max_length=200, verbose_name="名称")
    description = models.TextField(verbose_name="描述")
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='recipes',
        verbose_name="分类"
    )
    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default='medium',
        verbose_name="难度"
    )
    prep_time = models.IntegerField(help_text="准备时间 (分钟)", verbose_name="准备时间")
    cook_time = models.IntegerField(help_text="烹饪时间 (分钟)", verbose_name="烹饪时间")
    servings = models.IntegerField(default=4, help_text="份数", verbose_name="份数")
    
    # 营养信息 (自动计算)
    calories = models.FloatField(null=True, blank=True, verbose_name="卡路里 (kcal)")
    protein = models.FloatField(null=True, blank=True, verbose_name="蛋白质 (g)")
    fat = models.FloatField(null=True, blank=True, verbose_name="脂肪 (g)")
    carbohydrates = models.FloatField(null=True, blank=True, verbose_name="碳水化合物 (g)")
    
    image = models.ImageField(upload_to='recipes/', null=True, blank=True, verbose_name="图片")
    is_favorite = models.BooleanField(default=False, verbose_name="收藏")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "菜谱"
        verbose_name_plural = "菜谱"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class RecipeIngredient(models.Model):
    """菜谱食材"""
    recipe = models.ForeignKey(
        Recipe, 
        on_delete=models.CASCADE, 
        related_name='recipe_ingredients',
        verbose_name="菜谱"
    )
    ingredient = models.ForeignKey(
        'ingredients.Ingredient',
        on_delete=models.CASCADE,
        verbose_name="食材"
    )
    quantity = models.FloatField(
        validators=[MinValueValidator(0)],
        help_text="数量",
        verbose_name="数量"
    )
    unit = models.CharField(max_length=20, help_text="单位 (g, ml, 个等)", verbose_name="单位")
    notes = models.CharField(max_length=200, blank=True, verbose_name="备注")
    
    class Meta:
        verbose_name = "菜谱食材"
        verbose_name_plural = "菜谱食材"
        unique_together = ['recipe', 'ingredient']
    
    def __str__(self):
        return f"{self.recipe.name} - {self.ingredient.name}"


class Step(models.Model):
    """制作步骤"""
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='steps',
        verbose_name="菜谱"
    )
    order = models.IntegerField(verbose_name="顺序")
    description = models.TextField(verbose_name="描述")
    image = models.ImageField(upload_to='steps/', null=True, blank=True, verbose_name="图片")
    
    class Meta:
        verbose_name = "步骤"
        verbose_name_plural = "步骤"
        ordering = ['order']
    
    def __str__(self):
        return f"{self.recipe.name} - 步骤 {self.order}"
