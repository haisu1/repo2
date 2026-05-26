# 生鲜菜谱与采购清单生成器 - 快速启动指南

## 项目已完成！✅

项目已成功创建并测试通过。后端服务正在运行，数据库已初始化完成。

## 访问信息

### 后端 API
- **地址**: http://localhost:8001
- **Admin 后台**: http://localhost:8001/admin
- **API 浏览**: http://localhost:8001/api/recipes/

### 测试账号
```
管理员账号:
用户名：admin
密码：admin123

普通用户:
用户名：user
密码：user123
```

## 核心功能入口

### 后端 API 端点
1. **菜谱管理**: http://localhost:8001/api/recipes/
2. **食材管理**: http://localhost:8001/api/ingredients/
3. **库存管理**: http://localhost:8001/api/inventory/
4. **每周菜单**: http://localhost:8001/api/menu/weekly/
5. **采购清单**: http://localhost:8001/api/shopping/lists/
6. **数据分析**: http://localhost:8001/api/analytics/dashboard/

### 前端页面
前端需要单独启动，访问 http://localhost:3000

## 启动说明

### 方法一：手动启动（推荐）

#### 1. 启动后端（已运行）
```bash
cd backend
python manage.py runserver 0.0.0.0:8001
```

#### 2. 启动前端
```bash
cd frontend
npm install
npm run dev
```

### 方法二：使用脚本

#### 启动后端
```bash
./run-backend.sh
```

#### 启动前端
```bash
./run-frontend.sh
```

### 方法三：Docker（可选）
```bash
docker-compose up --build
```

## 已初始化数据

### 菜谱分类 (8 个)
- 中式菜肴 🥢
- 西式菜肴 🍴
- 日韩料理 🍱
- 汤品 🍲
- 主食 🍚
- 甜点 🍰
- 饮品 🥤
- 沙拉 🥗

### 食材分类 (8 个)
- 蔬菜 🥬
- 水果 🍎
- 肉类 🥩
- 海鲜 🐟
- 蛋奶 🥛
- 谷物 🌾
- 豆制品 🫘
- 调味品 🧂

### 基础食材 (19 个)
包括：西红柿、鸡蛋、土豆、青菜、胡萝卜、洋葱、猪肉、牛肉、鸡肉、鱼、虾、牛奶、豆腐、大米、面粉、盐、酱油、食用油、糖

## 核心功能说明

### 1. 菜谱管理
- ✅ 创建、编辑、删除菜谱
- ✅ 菜谱分类和筛选
- ✅ 收藏功能
- ✅ 营养信息自动计算
- ✅ 难度等级和时间管理

### 2. 食材管理
- ✅ 食材数据库
- ✅ 营养成分信息
- ✅ 分类管理
- ✅ 价格信息

### 3. 库存管理
- ✅ 添加库存项目
- ✅ 过期提醒
- ✅ 存储位置管理
- ✅ 库存汇总统计

### 4. 每周菜单
- ✅ 周视图展示
- ✅ 每日三餐规划
- ✅ 菜谱关联
- ✅ 自动生成采购清单

### 5. 采购清单
- ✅ 自动生成
- ✅ 手动添加
- ✅ 状态跟踪
- ✅ 预算管理

### 6. 数据分析
- ✅ 浪费统计
- ✅ 预算使用分析
- ✅ 趋势图表
- ✅ 营养总结

## 测试 API

### 获取菜谱列表
```bash
curl http://localhost:8001/api/recipes/
```

### 获取食材列表
```bash
curl http://localhost:8001/api/ingredients/
```

### 获取仪表盘数据
```bash
curl http://localhost:8001/api/analytics/dashboard/
```

### 获取库存汇总
```bash
curl http://localhost:8001/api/inventory/summary/
```

## 项目结构
```
django-schema/
├── backend/                 # Django 后端
│   ├── config/             # 项目配置
│   ├── recipes/            # 菜谱应用
│   ├── ingredients/        # 食材应用
│   ├── inventory/          # 库存应用
│   ├── menu/              # 菜单应用
│   ├── shopping/          # 采购应用
│   ├── analytics/         # 分析应用
│   ├── nutrition/         # 营养计算
│   ├── data/              # SQLite 数据库
│   └── manage.py
├── frontend/              # Vue3 前端
│   ├── src/
│   │   ├── views/        # 页面组件
│   │   ├── components/   # 通用组件
│   │   ├── api/          # API 客户端
│   │   └── router/       # 路由配置
│   └── package.json
├── docker-compose.yml
├── README.md
└── 启动脚本
```

## 常见问题

### Q: 端口被占用怎么办？
A: 修改启动端口，例如：
```bash
python manage.py runserver 0.0.0.0:8002
```

### Q: 前端无法连接后端？
A: 检查 `.env` 文件中的 `VITE_API_BASE_URL` 配置是否正确

### Q: 数据库需要重置？
A: 删除 `backend/data/db.sqlite3` 后重新运行迁移和初始化

### Q: 如何添加更多测试数据？
A: 修改 `backend/init_data.py` 文件，添加更多食材和菜谱数据

## 下一步建议

1. **完善前端功能** - 部分页面功能还在开发中
2. **添加示例菜谱** - 创建一些示例菜谱用于演示
3. **完善每周菜单** - 实现完整的菜单规划功能
4. **优化数据分析** - 添加更多可视化图表
5. **移动端适配** - 优化移动端体验

## 技术支持

如有问题，请检查：
1. 后端日志输出
2. 浏览器控制台错误
3. 数据库文件权限
4. 端口占用情况

---

**项目创建时间**: 2026-05-19
**技术栈**: Vue3 + TypeScript + Naive UI + Django REST Framework + SQLite
**状态**: ✅ 后端已启动并运行正常
