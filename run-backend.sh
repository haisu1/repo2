#!/bin/bash

# 快速启动后端进行测试
cd backend

# 创建数据目录
mkdir -p data

# 安装依赖
echo "Installing dependencies..."
pip install -r requirements.txt

# 数据库迁移
echo "Running migrations..."
python manage.py migrate

# 初始化数据
echo "Seeding data..."
python manage.py seed_data

# 创建测试用户
echo "Creating test users..."
python manage.py create_test_users

echo ""
echo "✅ 后端初始化完成!"
echo ""
echo "🚀 启动后端服务..."
python manage.py runserver 0.0.0.0:8000
