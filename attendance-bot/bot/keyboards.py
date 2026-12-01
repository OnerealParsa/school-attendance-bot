from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton("📝 ثبت حضور", callback_data="attendance:checkin")]])

def admin_approval_keyboard(request_id: str, user_id: int) -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("✅ تایید", callback_data=f"attendance:approve:{request_id}"),
            InlineKeyboardButton("❌ رد", callback_data=f"attendance:reject:{request_id}")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)
