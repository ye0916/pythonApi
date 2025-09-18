from fastapi import FastAPI
from app.api import streaming

app = FastAPI(title="Streaming API Demo", description="A demo of different streaming APIs with FastAPI")

app.include_router(streaming.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI Streaming API Demo"}