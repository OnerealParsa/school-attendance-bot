from __future__ import annotations
import logging
import uuid
from datetime import datetime
import jdatetime
from telegram import Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes
from bot.keyboards import main_menu, admin_approval_keyboard

logger = logging.getLogger(__name__)

def is_admin(user_id: int, context: ContextTypes.DEFAULT_TYPE) -> bool:
    settings = context.application.bot_data.get("settings")
    if not settings:
        return False
    return user_id in settings.admin_ids

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    name = update.effective_user.full_name or "کاربر"
    await update.effective_message.reply_text(
        f"سلام {name} 👋\nبرای ثبت حضور، دکمه زیر را بزن.",
        reply_markup=main_menu(),
    )

async def whoami(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    settings = context.application.bot_data.get("settings")
    admin_ids = settings.admin_ids if settings else []
    is_admin_user = user.id in admin_ids
    await update.effective_message.reply_text(
        f"🆔 شناسه شما: `{user.id}`\n"
        f"👑 ادمین هستید؟ {'✅ بله' if is_admin_user else '❌ خیر'}\n"
        f"📋 لیست ادمین‌ها: {admin_ids}",
        parse_mode="Markdown",
    )

async def chatid(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = update.effective_chat
    await update.effective_message.reply_text(f"شناسه این گروه:\n`{chat.id}`", parse_mode="Markdown")

async def checkin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    try:
        await query.answer()
    except Exception:
        pass

    try:
        settings = context.application.bot_data.get("settings")
        if not settings:
            await query.edit_message_text("⚠️ خطای تنظیمات: ربات به درستی مقداردهی نشده است.")
            return

        group_id = settings.group_chat_id
        if group_id is None:
            await query.edit_message_text("⚠️ هنوز گروه مقصد تنظیم نشده است.")
            return

        user = query.from_user
        now = datetime.now(settings.timezone)
        now_jalali = jdatetime.datetime.fromgregorian(datetime=now)
        
        seen = context.application.bot_data.setdefault("checked_in", set())
        pending = context.application.bot_data.setdefault("pending_requests", {})
        
        key = (now.date().isoformat(), user.id)
        if key in seen:
            await query.edit_message_text("⚠️ حضور شما امروز قبلاً ثبت شده است.")
            return

        request_id = str(uuid.uuid4())[:8]
        full_name = user.full_name or "بدون نام"
        username = f" (@{user.username})" if user.username else ""
        
        pending[request_id] = {
            "user_id": user.id,
            "full_name": full_name,
            "username": username,
            "date": now_jalali.strftime("%Y/%m/%d"),
            "time": now.strftime("%H:%M"),
            "key": key,
        }

        if not settings.admin_ids:
            await query.edit_message_text("⚠️ هیچ ادمینی تنظیم نشده است. لطفاً ADMIN_IDS را در تنظیمات وارد کنید.")
            return

        admin_message = (
            "🔔 درخواست جدید حضور\n"
            f"👤 نام: {full_name}{username}\n"
            f"🆔 شناسه: `{user.id}`\n"
            f"📅 تاریخ: {pending[request_id]['date']}\n"
            f"🕒 ساعت: {pending[request_id]['time']}\n\n"
            f"شناسه درخواست: {request_id}"
        )
        
        success_count = 0
        failed_admins = []
        for admin_id in settings.admin_ids:
            try:
                await context.bot.send_message(
                    chat_id=admin_id, 
                    text=admin_message, 
                    parse_mode="Markdown",
                    reply_markup=admin_approval_keyboard(request_id, user.id)
                )
                success_count += 1
                logger.info("Approval request sent to admin %s", admin_id)
            except Exception as e:
                logger.exception("Failed to send to admin %s", admin_id)
                failed_admins.append(f"{admin_id}: {e}")

        if success_count > 0:
            await query.edit_message_text("✅ درخواست شما ثبت شد و برای تایید به ادمین‌ها ارسال شد. لطفاً منتظر بمانید.")
        else:
            error_details = "\n".join(failed_admins)
            await query.edit_message_text(
                "⚠️ ارسال درخواست به هیچ ادمینی موفق نبود.\n\n"
                "دلایل احتمالی:\n"
                "• ادمین‌ها هنوز به ربات /start نداده‌اند\n"
                "• ADMIN_IDS اشتباه است\n\n"
                f"جزئیات خطا:\n{error_details}"
            )
    except Exception as e:
        logger.exception("Error in checkin handler")
        try:
            await query.edit_message_text(f"⚠️ خطای غیرمنتظره: {e}")
        except Exception:
            pass

async def handle_approval(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    
    admin_id = query.from_user.id
    if not is_admin(admin_id, context):
        await query.answer("⛔ شما ادمین نیستید.", show_alert=True)
        return

    data = query.data.split(":")
    action = data[1]
    request_id = data[2]

    pending: dict[str, dict] = context.application.bot_data.get("pending_requests", {})
    if request_id not in pending:
        await query.edit_message_text("⚠️ این درخواست قبلاً بررسی شده یا منقضی شده است.")
        return

    req = pending.pop(request_id)
    settings = context.application.bot_data["settings"]
    group_id = settings.group_chat_id
    user_id = req["user_id"]
    full_name = req["full_name"]
    username = req["username"]
    date_str = req["date"]
    time_str = req["time"]
    key = req["key"]

    if action == "approve":
        seen = context.application.bot_data.setdefault("checked_in", set())
        seen.add(key)

        group_message = (
            "✅ ثبت حضور\n"
            f"👤 نام: {full_name}{username}\n"
            f"🆔 شناسه تلگرام: `{user_id}`\n"
            f"📅 تاریخ: {date_str}\n"
            f"🕒 ساعت: {time_str}"
        )
        try:
            await context.bot.send_message(chat_id=group_id, text=group_message, parse_mode="Markdown")
            await query.edit_message_text(f"✅ حضور {full_name} تایید و در گروه اعلام شد.")
        except Exception as e:
            logger.exception("Could not send to group")
            pending[request_id] = req
            await query.edit_message_text(f"❌ خطا در ارسال به گروه: {e}")

    elif action == "reject":
        try:
            await context.bot.send_message(chat_id=user_id, text="❌ درخواست حضور شما توسط ادمین رد شد.")
        except Exception as e:
            logger.warning(f"Could not notify user {user_id}: {e}")
        
        await query.edit_message_text(f"❌ درخواست {full_name} رد شد.")

async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.exception("Unhandled Telegram update error", exc_info=context.error)

def register(application: Application) -> None:
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("whoami", whoami))
    application.add_handler(CommandHandler("chatid", chatid))
    application.add_handler(CallbackQueryHandler(checkin, pattern=r"^attendance:checkin$"))
    application.add_handler(CallbackQueryHandler(handle_approval, pattern=r"^attendance:(approve|reject):"))
    application.add_error_handler(on_error)
