# FastAPI Quote API

金融行情接口服务 · 项目A

## 目录结构

```
fastapi_quote_api/
├── app/
│   ├── routers/          # 路由：接口定义
│   │   ├── health.py     # 健康检查
│   │   └── quotes.py     # 行情 / 指标接口
│   ├── services/         # 业务逻辑
│   │   ├── mock_quotes.py    # 模拟行情数据（后续替换为真实数据源）
│   │   └── quote_service.py  # 分页、查最新、算指标
│   ├── models/           # 数据库模型（预留，后续接表）
│   ├── schemas/          # 入参/出参模型
│   │   └── quote.py
│   ├── config.py         # 配置读取
│   ├── database.py       # 数据库连接
│   ├── logger_config.py  # 日志配置
│   └── main.py           # 应用入口
├── .env                  # 本地环境变量（不提交 Git）
├── requirements.txt
└── run.sh
```

## 三步跑起来

**1. 创建虚拟环境并安装依赖**

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**2. 检查配置**

`.env` 默认使用 SQLite，无需额外安装数据库：

```
DATABASE_URL=sqlite:///./quote.db
```

**3. 启动服务**

```bash
bash run.sh
# Windows 没有 bash 时：
# uvicorn app.main:app --reload --port 8000
```

打开浏览器访问：

- 接口文档：http://127.0.0.1:8000/docs
- 健康检查：http://127.0.0.1:8000/health

## 接口一览

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/quotes?page=&size=` | 行情列表，分页 |
| GET | `/quotes/{code}` | 单只股票最新行情 |
| GET | `/stocks/{code}/indicators` | 均线 MA5/MA10/MA20、涨跌幅 |
| GET | `/health` | 健康检查 |

- 股票代码校验：6 位数字，格式错误返回 **422**
- 股票不存在：返回 **404**，统一错误结构 `{"detail": "..."}`

## 验收标准

- [ ] 服务一条命令启动，控制台无报错
- [ ] `/docs` 能看到全部 4 个接口并逐个点通
- [ ] `/quotes?page=1&size=10` 返回分页结构（page / size / total / items）
- [ ] `/quotes/600519` 返回最新一条行情
- [ ] `/stocks/600519/indicators` 返回均线和涨跌幅
- [ ] 代码格式错误返回 422，不存在的股票返回 404
