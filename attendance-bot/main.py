"""Telegram attendance notifier + lightweight health endpoint. No database."""
from __future__ import annotations
import asyncio
import logging
import time
import httpx
import uvicorn
from telegram.ext import ApplicationBuilder
from config import load_settings
from bot.handlers import register
from web import app as web_module

logger = logging.getLogger("main")

def setup_logging(level: str) -> None:
    logging.basicConfig(level=getattr(logging, level, logging.INFO), format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)

async def self_ping_loop(url: str, interval: int) -> None:
    async with httpx.AsyncClient(timeout=10.0) as client:
        while True:
            await asyncio.sleep(interval)
            try:
                response = await client.get(url)
                if response.status_code != 200:
                    logger.warning("Self-ping returned HTTP %s", response.status_code)
            except Exception as exc:
                logger.warning("Self-ping failed: %s", exc)

async def main() -> None:
    settings = load_settings()
    setup_logging(settings.log_level)
    logger.info("Starting database-free attendance bot")
    logger.info("Configured admin IDs: %s", settings.admin_ids)
    if not settings.admin_ids:
        logger.warning("⚠️ ADMIN_IDS is empty — no admin will receive approval requests!")
        
    application = ApplicationBuilder().token(settings.bot_token).concurrent_updates(False).build()
    application.bot_data["settings"] = settings
    application.bot_data["checked_in"] = set()
    application.bot_data["pending_requests"] = {}

    web_module.runtime.update(bot_up=False, started_at=time.time())
    await application.initialize()
    register(application)
    await application.start()
    await application.updater.start_polling()
    web_module.runtime["bot_up"] = True
    logger.info("Bot is polling")

    tasks = []
    if settings.self_ping_enabled and settings.render_external_url:
        tasks.append(asyncio.create_task(self_ping_loop(f"{settings.render_external_url}/health", settings.self_ping_interval)))

    server = uvicorn.Server(uvicorn.Config(web_module.app, host="0.0.0.0", port=settings.port, log_level="warning", access_log=False))
    try:
        await server.serve()
    finally:
        web_module.runtime["bot_up"] = False
        for task in tasks:
            task.cancel()
        await application.updater.stop()
        await application.stop()
        
        await application.shutdown()

if __name__ == "__main__":
    asyncio.run(main())
