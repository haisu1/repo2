from django.db import models
from django.utils import timezone


class InventoryItem(models.Model):
    """库存项目"""
    STORAGE_LOCATIONS = [
        ('fridge', '冷藏室'),
        ('freezer', '冷冻室'),
        ('pantry', '储藏室'),
        ('counter', '台面'),
    ]
    
    ingredient = models.ForeignKey(
        'ingredients.Ingredient',
        on_delete=models.CASCADE,
        related_name='inventory_items',
        verbose_name="食材"
    )
    quantity = models.FloatField(verbose_name="数量")
    unit = models.CharField(max_length=20, verbose_name="单位")
    
    # 日期信息
    purchase_date = models.DateField(default=timezone.now, verbose_name="购买日期")
    expiry_date = models.DateField(verbose_name="过期日期")
    
    # 存储位置
    storage_location = models.CharField(
        max_length=20,
        choices=STORAGE_LOCATIONS,
        default='fridge',
        verbose_name="存储位置"
    )
    
    # 备注
    notes = models.TextField(blank=True, verbose_name="备注")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "库存项目"
        verbose_name_plural = "库存项目"
        ordering = ['expiry_date']
    
    def __str__(self):
        return f"{self.ingredient.name} - {self.quantity}{self.unit}"
    
    def is_expired(self):
        """检查是否已过期"""
        return timezone.now().date() > self.expiry_date
    
    def days_until_expiry(self):
        """距离过期还有多少天"""
        delta = self.expiry_date - timezone.now().date()
        return delta.days
