from __future__ import annotations
import time
from fastapi import FastAPI
from fastapi.responses import JSONResponse, PlainTextResponse
runtime: dict = {}
app = FastAPI(title="Attendance Bot", docs_url=None, redoc_url=None, openapi_url=None)

@app.get("/", response_class=PlainTextResponse)
async def root() -> str:
    return "Attendance Bot is running."

@app.get("/health")
async def health() -> JSONResponse:
    return JSONResponse({"status": "ok", "bot_up": bool(runtime.get("bot_up")), "uptime_seconds": int(time.time() - runtime.get("started_at", time.time()))})
