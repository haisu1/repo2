#!/bin/bash

# 快速启动前端进行测试
cd frontend

# 安装依赖
echo "Installing dependencies..."
npm install

echo ""
echo "✅ 前端依赖安装完成!"
echo ""
echo "🚀 启动前端开发服务器..."
npm run dev
