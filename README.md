# BackPlat 后端项目说明

微信小程序 `miniprogram-Exchange` 的 Django 后端服务。

---

## 项目结构总览

```
BackPlat/
├── manage.py                  # Django 管理入口
├── db.sqlite3                 # SQLite 数据库文件
├── media/                     # 用户上传文件目录
│   ├── welcome/               # 开屏欢迎页图片
│   ├── banner/                # 首页轮播图
│   ├── posts/                 # 发布帖图片
│   └── notice/                # 公告图片
├── wx_backPlat/               # Django 项目配置包
│   ├── settings.py            # 项目全局配置
│   ├── urls.py                # 根路由配置
│   ├── wsgi.py                # WSGI 服务入口
│   └── asgi.py                # ASGI 服务入口
├── app01/                     # 主功能应用
│   ├── models.py              # 数据表模型定义 ★
│   ├── views.py               # API 视图逻辑 ★
│   ├── serializer.py          # 数据序列化器 ★
│   ├── urls.py                # API 路由配置 ★
│   ├── admin.py               # 后台管理注册 ★
│   ├── apps.py                # 应用配置
│   ├── tests.py               # 单元测试（暂空）
│   └── migrations/            # 数据库迁移记录
└── .venv/                     # Python 虚拟环境
```

> 标 ★ 的文件是开发中主要关注的文件。

---

## 各文件功能说明

### 根目录

| 文件 | 类型 | 功能 |
|------|------|------|
| `manage.py` | 管理脚本 | Django 命令行入口，通过它执行 `runserver`、`migrate` 等操作 |
| `db.sqlite3` | 数据文件 | SQLite 数据库，所有表数据存储于此 |
| `media/` | 目录 | 存放用户上传的图片文件 |

### 项目配置包 `wx_backPlat/`

| 文件 | 类型 | 功能 |
|------|------|------|
| `settings.py` | 配置 | 项目全局配置：注册应用、数据库设置、时区、媒体文件路径等 |
| `urls.py` | 路由 | 根路由：将 `/admin/` 指向管理后台，`/app01/` 指向 API，`/media/` 指向文件服务 |
| `wsgi.py` | 服务 | WSGI 服务入口，用于生产环境部署（如 Gunicorn） |
| `asgi.py` | 服务 | ASGI 服务入口，用于异步服务器部署 |

### 功能应用 `app01/`

| 文件 | 类型 | 功能 |
|------|------|------|
| `models.py` | **数据表定义** | 定义所有数据库表的结构，每张表对应一个 Python 类 |
| `views.py` | **接口逻辑** | 定义 API 的处理逻辑：查询数据库、返回 JSON |
| `serializer.py` | **数据转换** | 定义模型数据与 JSON 之间的序列化规则 |
| `urls.py` | **接口路由** | 定义 API 端点与视图函数的对应关系 |
| `admin.py` | **后台注册** | 将数据表注册到 Django 管理后台，配置展示方式 |
| `apps.py` | 应用配置 | 应用元信息（名称、显示名） |
| `tests.py` | 测试 | 单元测试文件（可后续补充） |
| `migrations/` | 迁移记录 | 数据库表结构变更的版本记录，自动生成 |

---

## 数据表一览

定义于 `app01/models.py`，共 6 张表：

| 表名 | 模型类 | 说明 | 主要字段 |
|------|--------|------|---------|
| 欢迎表 | `Welcome` | 开屏启动页图片 | img, order |
| 轮播图表 | `Banners` | 首页轮播图 | img, order, is_delete |
| 公告表 | `Notice` | 首页公告 | title, content, img |
| 分类表 | `Category` | 帖子分类（二手/宠物/互助/广场） | name, code, order |
| 发布表 | `Post` | 首页帖子卡片 | user, title, description, category, status, 互动计数 |
| 发布图片表 | `PostImage` | 帖子关联图片 | post, image, order |

---

## API 接口一览

定义于 `app01/urls.py` + `views.py`，完整请求路径需加 `/app01/` 前缀：

| 方法 | 路径 | 功能 | 参数 |
|------|------|------|------|
| GET | `/app01/welcome/` | 获取开屏图 URL | — |
| GET | `/app01/banner/` | 获取轮播图 + 最新公告 | — |
| GET | `/app01/posts/` | 分页获取已发布帖子 | `?category=code` 按分类过滤，`?page=N` 翻页 |
| GET | `/app01/posts/<id>/` | 获取单条帖子详情 | — |
| POST | `/app01/posts/` | 创建新帖子 | — |
| PUT/PATCH | `/app01/posts/<id>/` | 更新帖子 | — |
| DELETE | `/app01/posts/<id>/` | 删除帖子 | — |

---

## 后台管理（Admin）

访问 `http://127.0.0.1:8000/admin/` 登录后可在线管理所有数据。

各表在后台的功能：

| 表 | 列表显示 | 操作 |
|----|---------|------|
| 欢迎表 / 轮播图 / 公告表 | 默认展示 | 增删改查 |
| 分类表 | name, code, order, create_time | order 可直接在列表编辑 |
| 发布表 | 标题、发布者、分类、状态、时间 | 支持按状态/分类筛选、按标题搜索；**状态和软删除可在列表直接切换** |
| 发布图片表 | 所属发布、图片路径、排序 | 编辑帖子时下方可**内联管理图片**（上传/排序/删除） |

---

## 启动方式

```bash
# 确保在 BackPlat 目录下
cd D:\MyCode\BackPlat

# 激活虚拟环境（Windows）
.venv\Scripts\activate

# 启动开发服务器
python manage.py runserver
```

启动后：

- API 接口：`http://127.0.0.1:8000/app01/`
- 管理后台：`http://127.0.0.1:8000/admin/`

常用管理命令：

```bash
python manage.py makemigrations    # 生成数据库迁移文件
python manage.py migrate           # 执行迁移（更新表结构）
python manage.py createsuperuser   # 创建管理员账号
```

---

## 技术栈

| 组件 | 技术 |
|------|------|
| 框架 | Django 5.2.1 |
| API | Django REST Framework 3.16.0 |
| 数据库 | SQLite（开发）/ 可切换 PostgreSQL 等 |
| 后台UI | SimpleUI（中文美化版） |
| 运行环境 | Python 3.13（虚拟环境 `.venv/`） |
