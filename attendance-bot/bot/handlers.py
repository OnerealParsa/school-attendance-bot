from __future__ import annotations
import logging
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes
from bot.keyboards import main_menu

logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    name = update.effective_user.full_name or "کاربر"
    await update.effective_message.reply_text(
        f"سلام {name} 👋\nبرای ثبت حضور، دکمه زیر را بزن.",
        reply_markup=main_menu(),
    )

async def chatid(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = update.effective_chat
    await update.effective_message.reply_text(f"شناسه این گروه:\n`{chat.id}`", parse_mode="Markdown")

async def checkin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    settings = context.application.bot_data["settings"]
    group_id = settings.group_chat_id
    if group_id is None:
        await query.answer("هنوز گروه مقصد تنظیم نشده است.", show_alert=True)
        return

    user = query.from_user
    now = datetime.now(settings.timezone)
    # In-memory duplicate protection only; resets when the process restarts.
    seen: set[tuple[str, int]] = context.application.bot_data.setdefault("checked_in", set())
    key = (now.date().isoformat(), user.id)
    if key in seen:
        await query.answer("حضور شما امروز قبلاً ثبت شده است.", show_alert=True)
        return

    full_name = " ".join((user.first_name or "", user.last_name or "")).strip() or "بدون نام"
    username = f" (@{user.username})" if user.username else ""
    message = (
        "✅ ثبت حضور\n"
        f"👤 نام: {full_name}{username}\n"
        f"🆔 شناسه تلگرام: `{user.id}`\n"
        f"📅 تاریخ: {now:%Y/%m/%d}\n"
        f"🕒 ساعت: {now:%H:%M}"
    )
    try:
        await context.bot.send_message(chat_id=group_id, text=message, parse_mode="Markdown")
    except Exception:
        logger.exception("Could not send attendance to group %s", group_id)
        await query.answer("ارسال به گروه انجام نشد. دسترسی ربات و شناسه گروه را بررسی کنید.", show_alert=True)
        return

    seen.add(key)
    await query.answer("حضور ثبت و در گروه اعلام شد.")
    await query.edit_message_text("✅ حضور شما با موفقیت در گروه اعلام شد.", reply_markup=main_menu())

async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.exception("Unhandled Telegram update error", exc_info=context.error)


def register(application: Application) -> None:
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("chatid", chatid))
    application.add_handler(CallbackQueryHandler(checkin, pattern=r"^attendance:checkin$"))
    application.add_error_handler(on_error)
