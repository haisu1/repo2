from django.db import models


class WeeklyMenu(models.Model):
    """每周菜单"""
    year = models.IntegerField(verbose_name="年份")
    week = models.IntegerField(verbose_name="周数")
    
    # 自动生成的采购清单
    shopping_list_generated = models.BooleanField(default=False, verbose_name="已生成采购清单")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "每周菜单"
        verbose_name_plural = "每周菜单"
        unique_together = ['year', 'week']
        ordering = ['-year', '-week']
    
    def __str__(self):
        return f"{self.year}年第{self.week}周"


class DayMenu(models.Model):
    """每日菜单"""
    MEAL_TYPES = [
        ('breakfast', '早餐'),
        ('lunch', '午餐'),
        ('dinner', '晚餐'),
        ('snack', '加餐'),
    ]
    
    weekly_menu = models.ForeignKey(
        WeeklyMenu,
        on_delete=models.CASCADE,
        related_name='day_menus',
        verbose_name="每周菜单"
    )
    day_of_week = models.IntegerField(
        choices=[
            (0, '周一'),
            (1, '周二'),
            (2, '周三'),
            (3, '周四'),
            (4, '周五'),
            (5, '周六'),
            (6, '周日'),
        ],
        verbose_name="星期"
    )
    meal_type = models.CharField(
        max_length=20,
        choices=MEAL_TYPES,
        default='dinner',
        verbose_name="餐型"
    )
    recipe = models.ForeignKey(
        'recipes.Recipe',
        on_delete=models.SET_NULL,
        null=True,
        related_name='day_menus',
        verbose_name="菜谱"
    )
    notes = models.TextField(blank=True, verbose_name="备注")
    
    class Meta:
        verbose_name = "每日菜单"
        verbose_name_plural = "每日菜单"
        ordering = ['day_of_week', 'meal_type']
        unique_together = ['weekly_menu', 'day_of_week', 'meal_type']
    
    def __str__(self):
        meal_name = dict(self.MEAL_TYPES)[self.meal_type]
        day_name = dict(self._meta.get_field('day_of_week').choices)[self.day_of_week]
        return f"{self.weekly_menu} {day_name} {meal_name}"
