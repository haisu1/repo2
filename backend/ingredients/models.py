from django.db import models


class IngredientCategory(models.Model):
    """食材分类"""
    name = models.CharField(max_length=100, verbose_name="分类名称")
    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='children',
        verbose_name="父分类"
    )
    icon = models.CharField(max_length=50, blank=True, verbose_name="图标")
    
    class Meta:
        verbose_name = "食材分类"
        verbose_name_plural = "食材分类"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Ingredient(models.Model):
    """食材"""
    name = models.CharField(max_length=200, verbose_name="名称")
    category = models.ForeignKey(
        IngredientCategory,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ingredients',
        verbose_name="分类"
    )
    unit = models.CharField(max_length=20, default='g', verbose_name="默认单位")
    
    # 营养信息 (每 100g)
    calories = models.FloatField(default=0, verbose_name="卡路里 (kcal)")
    protein = models.FloatField(default=0, verbose_name="蛋白质 (g)")
    fat = models.FloatField(default=0, verbose_name="脂肪 (g)")
    carbohydrates = models.FloatField(default=0, verbose_name="碳水化合物 (g)")
    fiber = models.FloatField(default=0, verbose_name="膳食纤维 (g)")
    
    # 价格信息
    price_per_unit = models.FloatField(default=0, verbose_name="单价")
    
    # 其他
    shelf_life = models.IntegerField(
        default=7,
        help_text="保质期 (天)",
        verbose_name="保质期"
    )
    storage_tips = models.TextField(blank=True, verbose_name="储存建议")
    image = models.ImageField(upload_to='ingredients/', null=True, blank=True, verbose_name="图片")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "食材"
        verbose_name_plural = "食材"
        ordering = ['name']
    
    def __str__(self):
        return self.name
