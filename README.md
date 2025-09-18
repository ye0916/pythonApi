# FastAPI Streaming API Demo

这是一个使用 FastAPI 实现的流式 API 演示项目。

## 项目介绍

本项目演示了如何使用 FastAPI 创建各种类型的流式 API，包括：

- 简单数据流
- JSON 数据流
- 实时日志流
- 服务器发送事件 (SSE)
- 无限数据流

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行项目

```bash
python run.py
```

或者使用 uvicorn 直接运行：

```bash
uvicorn main:app --reload
```

## API 端点

所有端点都在 `/api/v1/stream` 前缀下：

- `GET /api/v1/stream/simple` - 简单数据流
- `GET /api/v1/stream/json` - JSON 数据流
- `GET /api/v1/stream/logs` - 实时日志流
- `GET /api/v1/stream/numbers` - 数字流
- `GET /api/v1/stream/events` - 服务器发送事件流
- `GET /api/v1/stream/infinite` - 无限计数器流

## 测试流式 API

可以使用 curl 命令测试流式 API：

```bash
# 测试简单数据流
curl http://localhost:8000/api/v1/stream/simple

# 测试 JSON 数据流
curl http://localhost:8000/api/v1/stream/json

# 测试实时日志流
curl http://localhost:8000/api/v1/stream/logs
```

或者在浏览器中访问 FastAPI 的交互式文档：http://localhost:8000/docs

## 项目结构

```
.
├── app/
│   ├── api/
│   │   └── streaming.py    # 流式 API 路由
│   ├── core/
│   ├── schemas/
├── main.py                 # 主应用文件
├── run.py                  # 应用启动文件
├── requirements.txt        # 项目依赖
└── README.md               # 项目说明文件
```