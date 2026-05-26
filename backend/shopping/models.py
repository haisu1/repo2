from django.db import models
from django.utils import timezone


class ShoppingList(models.Model):
    """采购清单"""
    STATUS_CHOICES = [
        ('pending', '待采购'),
        ('in_progress', '采购中'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]
    
    title = models.CharField(max_length=200, verbose_name="标题")
    notes = models.TextField(blank=True, verbose_name="备注")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="状态"
    )
    
    # 预算
    budget = models.FloatField(null=True, blank=True, verbose_name="预算")
    estimated_total = models.FloatField(default=0, verbose_name="预估总价")
    actual_total = models.FloatField(default=0, verbose_name="实际总价")
    
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = "采购清单"
        verbose_name_plural = "采购清单"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def calculate_totals(self):
        """计算总价"""
        from django.db.models import Sum
        
        self.estimated_total = self.items.aggregate(
            total=models.Sum(models.F('quantity') * models.F('estimated_price'))
        )['total'] or 0
        
        self.actual_total = self.items.aggregate(
            total=models.Sum(models.F('quantity') * models.F('actual_price'))
        )['total'] or 0
        
        self.save()


class ShoppingItem(models.Model):
    """采购项"""
    shopping_list = models.ForeignKey(
        ShoppingList,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name="采购清单"
    )
    ingredient = models.ForeignKey(
        'ingredients.Ingredient',
        on_delete=models.CASCADE,
        verbose_name="食材"
    )
    quantity = models.FloatField(verbose_name="数量")
    unit = models.CharField(max_length=20, verbose_name="单位")
    
    # 价格
    estimated_price = models.FloatField(default=0, verbose_name="预估单价")
    actual_price = models.FloatField(default=0, verbose_name="实际单价")
    
    # 状态
    purchased = models.BooleanField(default=False, verbose_name="已采购")
    notes = models.CharField(max_length=200, blank=True, verbose_name="备注")
    
    class Meta:
        verbose_name = "采购项"
        verbose_name_plural = "采购项"
        ordering = ['purchased', 'ingredient__name']
    
    def __str__(self):
        status = "✓" if self.purchased else "○"
        return f"{status} {self.ingredient.name} - {self.quantity}{self.unit}"
