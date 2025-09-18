import asyncio
import json
from datetime import datetime
from fastapi import APIRouter
from fastapi.responses import StreamingResponse, JSONResponse
from typing import AsyncGenerator

router = APIRouter(prefix="/stream", tags=["streaming"])

# 模拟数据源
async def data_generator() -> AsyncGenerator[str, None]:
    """生成模拟数据"""
    for i in range(10):
        await asyncio.sleep(1)
        data = {
            "id": i,
            "timestamp": datetime.now().isoformat(),
            "value": f"data-{i}"
        }
        yield json.dumps(data) + "\n"

# 模拟实时日志
async def log_generator() -> AsyncGenerator[str, None]:
    """生成模拟日志"""
    logs = [
        "INFO: Application started",
        "DEBUG: Initializing components",
        "INFO: Database connected",
        "WARNING: Low memory",
        "INFO: User logged in",
        "ERROR: Connection timeout",
        "INFO: User logged out",
        "DEBUG: Cleaning up resources",
        "INFO: Application shutdown"
    ]
    
    for log in logs:
        await asyncio.sleep(0.5)
        yield f"{log}\n"

# 模拟实时事件流
async def sse_generator() -> AsyncGenerator[str, None]:
    """生成服务器发送事件"""
    for i in range(10):
        await asyncio.sleep(1)
        data = {
            "event": "update",
            "data": {
                "count": i,
                "timestamp": datetime.now().isoformat()
            }
        }
        yield f"data: {json.dumps(data)}\n\n"
    
    yield "event: end\ndata: Stream ended\n\n"

@router.get("/simple")
async def simple_stream():
    """
    简单的数据流示例
    """
    async def event_generator():
        for i in range(20):
            await asyncio.sleep(0.5)
            yield f"data: {i}\n\n"
    
    return StreamingResponse(event_generator(), media_type="text/event-stream")

@router.get("/json")
async def json_stream():
    """
    JSON数据流示例
    """
    return StreamingResponse(data_generator(), media_type="application/x-ndjson")

@router.get("/logs")
async def log_stream():
    """
    实时日志流示例
    """
    return StreamingResponse(log_generator(), media_type="text/plain")

@router.get("/numbers")
async def number_stream():
    """
    数字流示例
    """
    async def generate_numbers():
        for i in range(1, 101):
            await asyncio.sleep(0.1)
            yield f"{i}\n"
    
    return StreamingResponse(generate_numbers(), media_type="text/plain")

@router.get("/events")
async def sse_stream():
    """
    服务器发送事件流示例 (Server-Sent Events)
    """
    return StreamingResponse(sse_generator(), media_type="text/event-stream")

@router.get("/infinite")
async def infinite_counter():
    """
    无限计数器流示例
    """
    async def counter():
        i = 0
        while True:
            await asyncio.sleep(1)
            yield f"data: {{\"count\": {i}, \"timestamp\": \"{datetime.now().isoformat()}\"}}\n\n"
            i += 1
    
    return StreamingResponse(counter(), media_type="text/event-stream")