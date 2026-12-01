"""Shared wiring: services are constructed once (in main.py) and consumed
by every handler.

IMPORTANT: handlers must access these as `runtime.settings`, `runtime.user_service`,
etc. (module attribute access) — a plain `from bot.runtime import settings` would
copy the value at import time (None) and never see the real objects created later.
"""
from __future__ import annotations

from config import Settings
from database.database import Database
from services.admin_service import AdminService
from services.attendance_service import AttendanceService
from services.user_service import UserService


class Runtime:
    database: Database | None = None
    settings: Settings | None = None
    user_service: UserService | None = None
    attendance_service: AttendanceService | None = None
    admin_service: AdminService | None = None


runtime = Runtime()


def setup(db: Database, cfg: Settings) -> None:
    runtime.database = db
    runtime.settings = cfg
    runtime.user_service = UserService(db)
    runtime.attendance_service = AttendanceService(db, cfg.timezone)
    runtime.admin_service = AdminService(db)
