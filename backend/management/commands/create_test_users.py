"""
创建测试用户
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = '创建测试用户'

    def handle(self, *args, **kwargs):
        self.stdout.write('开始创建测试用户...')
        
        # 创建管理员用户
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('  ✓ 创建管理员账号：admin / admin123'))
        else:
            self.stdout.write('  - 管理员账号已存在')
        
        # 创建普通用户
        user, created = User.objects.get_or_create(
            username='user',
            defaults={
                'email': 'user@example.com',
                'is_staff': False,
                'is_superuser': False,
            }
        )
        if created:
            user.set_password('user123')
            user.save()
            self.stdout.write(self.style.SUCCESS('  ✓ 创建普通用户：user / user123'))
        else:
            self.stdout.write('  - 普通用户已存在')
        
        self.stdout.write(self.style.SUCCESS('✓ 测试用户创建完成!'))
