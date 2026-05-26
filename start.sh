#!/bin/bash

echo "🚀 启动生鲜菜谱与采购清单生成器..."

# 进入后端目录
cd backend

# 创建数据目录
mkdir -p data

# 数据库迁移
echo "📦 执行数据库迁移..."
python manage.py migrate

# 初始化基础数据
echo "🌱 初始化基础数据..."
python manage.py seed_data

# 创建测试用户
echo "👤 创建测试用户..."
python manage.py create_test_users

# 启动后端
echo "🔧 启动后端服务..."
python manage.py runserver 0.0.0.0:8000 &
BACKEND_PID=$!

# 等待后端启动
sleep 3

# 进入前端目录
cd ../frontend

# 安装依赖
echo "📦 安装前端依赖..."
npm install

# 启动前端
echo "🎨 启动前端服务..."
npm run dev

# 等待进程
wait $BACKEND_PID
