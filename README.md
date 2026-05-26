# 生鲜菜谱与采购清单生成器

一个基于 Vue3 + TypeScript + Naive UI 和 Django REST Framework 的家庭菜谱管理与智能采购清单生成系统。

## 项目状态

✅ **已验证可运行** - 项目已完成前后端联调测试，所有核心功能正常工作。

## 快速开始

### 环境要求

- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 一键启动（推荐）

```bash
# 1. 初始化数据库和示例数据（首次运行）
cd backend
python manage.py migrate
python init_data.py
python create_sample_data.py

# 2. 启动后端服务
python manage.py runserver 0.0.0.0:8000

# 3. 新开终端，启动前端服务
cd frontend
npm install
npm run dev
```

### 访问地址

- **前端应用**: http://localhost:3000
- **后端 API**: http://localhost:8000/api/
- **Admin 后台**: http://localhost:8000/admin/

### 测试账号

```
管理员账号:
用户名：admin
密码：admin123

普通用户:
用户名：user
密码：user123
```

## 核心功能

### 已实现功能

✅ **菜谱管理**
- 创建、编辑、删除菜谱
- 菜谱分类和筛选
- 收藏功能
- 营养信息自动计算
- 难度等级和时间管理

✅ **食材管理**
- 食材数据库（19种基础食材）
- 营养成分信息
- 分类管理
- 价格信息

✅ **库存管理**
- 添加库存项目
- 过期提醒
- 存储位置管理
- 库存汇总统计

✅ **每周菜单**
- 周视图展示
- 每日三餐规划
- 菜谱关联
- 自动生成采购清单

✅ **采购清单**
- 自动生成
- 手动添加
- 状态跟踪
- 预算管理

✅ **数据分析**
- 浪费统计
- 预算使用分析
- 趋势图表
- 营养总结

### 示例数据

项目已包含以下示例数据：

- **菜谱**: 6道（番茄炒蛋、红烧肉、清蒸鱼、土豆炖牛肉、宫保鸡丁、麻婆豆腐）
- **食材**: 19种（蔬菜、肉类、海鲜、蛋奶、谷物、调味品等）
- **库存**: 10项（西红柿、鸡蛋、土豆、猪肉、牛肉、鸡肉、鱼、牛奶、大米、食用油）
- **菜单**: 1周（本周菜单，包含每日三餐）
- **采购清单**: 1个（本周采购清单）

## 技术栈

### 前端
- Vue 3 (Composition API)
- TypeScript
- Naive UI
- Vue Router
- Pinia (状态管理)
- Chart.js (数据可视化)
- Axios (HTTP 客户端)

### 后端
- Django 4.2.7
- Django REST Framework 3.14.0
- SQLite (默认数据库)
- django-cors-headers

## 项目结构

```
.
├── backend/                 # Django 后端
│   ├── config/             # 项目配置
│   ├── recipes/            # 菜谱管理应用
│   ├── ingredients/        # 食材管理应用
│   ├── inventory/          # 库存管理应用
│   ├── menu/              # 菜单规划应用
│   ├── shopping/          # 采购清单应用
│   ├── analytics/         # 数据分析应用
│   ├── nutrition/         # 营养计算模块
│   ├── data/              # SQLite 数据库
│   ├── init_data.py       # 基础数据初始化
│   ├── create_sample_data.py  # 示例数据创建
│   └── manage.py
├── frontend/              # Vue3 前端
│   ├── src/
│   │   ├── views/        # 页面组件
│   │   ├── components/   # 通用组件
│   │   ├── api/          # API 客户端
│   │   └── router/       # 路由配置
│   └── package.json
├── docker-compose.yml
├── run-backend.sh        # 后端启动脚本
├── run-frontend.sh       # 前端启动脚本
└── README.md
```

## API 端点

### 菜谱管理
- `GET /api/recipes/` - 获取菜谱列表
- `POST /api/recipes/` - 创建菜谱
- `GET /api/recipes/{id}/` - 获取菜谱详情
- `PUT /api/recipes/{id}/` - 更新菜谱
- `DELETE /api/recipes/{id}/` - 删除菜谱
- `POST /api/recipes/{id}/toggle_favorite/` - 切换收藏状态
- `GET /api/recipes/random/` - 随机推荐菜谱

### 食材管理
- `GET /api/ingredients/` - 获取食材列表

### 库存管理
- `GET /api/inventory/` - 获取库存列表
- `POST /api/inventory/` - 添加库存
- `GET /api/inventory/summary/` - 库存汇总
- `GET /api/inventory/expiring/` - 即将过期食材

### 每周菜单
- `GET /api/menu/weekly/current/` - 获取当前周菜单
- `GET /api/menu/weekly/{year}/{week}/` - 获取指定周菜单
- `POST /api/menu/weekly/{id}/update_day_menu/` - 更新每日菜单
- `POST /api/menu/weekly/{id}/generate_shopping_list/` - 生成采购清单

### 采购清单
- `GET /api/shopping/lists/` - 获取采购清单列表
- `GET /api/shopping/lists/active/` - 获取活跃清单
- `POST /api/shopping/lists/{id}/complete/` - 标记完成
- `POST /api/shopping/lists/{id}/toggle_item/` - 切换采购项状态
- `GET /api/shopping/lists/stats/` - 采购统计

### 数据分析
- `GET /api/analytics/dashboard/` - 仪表盘统计
- `GET /api/analytics/waste-logs/stats/` - 浪费统计
- `GET /api/analytics/waste-logs/trends/` - 浪费趋势
- `GET /api/analytics/budget-overview/` - 预算概览

## 核心功能入口

### 前端页面
1. **仪表盘** - `/` - 数据统计和快捷操作
2. **菜谱库** - `/recipes` - 浏览和管理菜谱
3. **菜谱详情** - `/recipes/:id` - 查看菜谱详细信息
4. **每周菜单** - `/weekly-menu` - 规划每周饮食
5. **采购清单** - `/shopping` - 查看和管理采购清单
6. **库存管理** - `/inventory` - 管理食材库存
7. **数据分析** - `/analytics` - 查看统计图表

## 开发说明

### 后端开发

```bash
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 数据库迁移
python manage.py migrate

# 初始化基础数据
python init_data.py

# 创建示例数据
python create_sample_data.py

# 启动开发服务器
python manage.py runserver 0.0.0.0:8000
```

### 前端开发

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build
```

## Docker 部署（可选）

```bash
# 构建并启动
docker-compose up --build

# 访问应用
# 前端：http://localhost:3000
# 后端 API: http://localhost:8000
```

## 常见问题

### Q: 端口被占用怎么办？
A: 修改启动端口，例如：
```bash
# 后端使用其他端口
python manage.py runserver 0.0.0.0:8001

# 前端修改 vite.config.ts 中的端口配置
```

### Q: 前端无法连接后端？
A: 检查 `frontend/.env` 文件中的 `VITE_API_BASE_URL` 配置是否正确：
```
VITE_API_BASE_URL=http://localhost:8000/api
```

### Q: 数据库需要重置？
A: 删除 `backend/data/db.sqlite3` 后重新运行初始化：
```bash
rm backend/data/db.sqlite3
cd backend
python manage.py migrate
python init_data.py
python create_sample_data.py
```

### Q: 如何添加更多测试数据？
A: 修改 `backend/create_sample_data.py` 文件，添加更多菜谱和食材数据。

## 项目亮点

✅ **完整的数据模型**: 6个核心业务模块，数据关系清晰
✅ **自动营养计算**: 基于食材自动计算菜谱营养成分
✅ **智能采购清单**: 根据菜单自动生成采购清单
✅ **过期提醒**: 库存管理实用功能，支持过期和即将过期提醒
✅ **数据分析**: 浪费统计、预算分析、营养总结
✅ **现代化UI**: Vue3 + Naive UI，界面美观易用
✅ **TypeScript**: 类型安全的代码
✅ **响应式设计**: 支持不同屏幕尺寸

## 许可证

MIT License
