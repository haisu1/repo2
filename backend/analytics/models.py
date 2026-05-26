from django.db import models
from django.utils import timezone


class WasteLog(models.Model):
    """浪费记录"""
    WASTE_REASONS = [
        ('expired', '过期'),
        ('spoiled', '变质'),
        ('damaged', '损坏'),
        ('leftover', '剩余'),
        ('other', '其他'),
    ]
    
    ingredient = models.ForeignKey(
        'ingredients.Ingredient',
        on_delete=models.CASCADE,
        verbose_name="食材"
    )
    quantity = models.FloatField(verbose_name="数量")
    unit = models.CharField(max_length=20, verbose_name="单位")
    reason = models.CharField(
        max_length=20,
        choices=WASTE_REASONS,
        verbose_name="浪费原因"
    )
    notes = models.TextField(blank=True, verbose_name="备注")
    waste_date = models.DateField(default=timezone.now, verbose_name="浪费日期")
    cost = models.FloatField(default=0, verbose_name="成本损失")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "浪费记录"
        verbose_name_plural = "浪费记录"
        ordering = ['-waste_date']
    
    def __str__(self):
        return f"{self.ingredient.name} - {self.reason}"
    
    def save(self, *args, **kwargs):
        # 自动计算成本
        if not self.cost:
            self.cost = self.quantity * self.ingredient.price_per_unit
        super().save(*args, **kwargs)
