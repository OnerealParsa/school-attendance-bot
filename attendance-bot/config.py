"""Minimal environment configuration; no database or external storage."""
from __future__ import annotations
import os
from dataclasses import dataclass
from zoneinfo import ZoneInfo

class ConfigError(RuntimeError):
    pass

@dataclass(frozen=True)
class Settings:
    bot_token: str
    group_chat_id: int | None
    timezone: ZoneInfo
    port: int
    log_level: str
    self_ping_enabled: bool
    self_ping_interval: int
    render_external_url: str | None


def load_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise ConfigError("BOT_TOKEN is required. Get it from @BotFather.")
    raw_group = os.getenv("GROUP_CHAT_ID", "").strip()
    try:
        group_id = int(raw_group) if raw_group else None
    except ValueError as exc:
        raise ConfigError("GROUP_CHAT_ID must be a numeric Telegram chat ID.") from exc
    tz_name = os.getenv("TIMEZONE", "Asia/Tehran").strip()
    try:
        tz = ZoneInfo(tz_name)
    except Exception as exc:
        raise ConfigError(f"Invalid TIMEZONE: {tz_name}") from exc
    return Settings(
        bot_token=token,
        group_chat_id=group_id,
        timezone=tz,
        port=int(os.getenv("PORT", "10000")),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        self_ping_enabled=os.getenv("SELF_PING_ENABLED", "true").lower() in {"1", "true", "yes", "on"},
        self_ping_interval=max(60, int(os.getenv("SELF_PING_INTERVAL", "240"))),
        render_external_url=os.getenv("RENDER_EXTERNAL_URL", "").strip() or None,
    )
