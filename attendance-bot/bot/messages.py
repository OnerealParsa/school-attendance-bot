"""All user-facing Persian texts — single source of truth."""

SEPARATOR = "━━━━━━━━━━━━━━"

# ---- general ----
WELCOME = (
    "👋 سلام {first_name} عزیز!\n\n"
    "به ربات حضور و غیاب آموزشگاه خوش آمدید.\n"
    "برای ثبت حضور یکی از گزینه‌های زیر را انتخاب کنید:"
)

WELCOME_NEW = (
    "👋 سلام {first_name} عزیز!\n\n"
    "به ربات حضور و غیاب آموزشگاه خوش آمدید.\n\n"
    "قبل از شروع، لطفاً نام و نام خانوادگی خود را وارد کنید.\n\n"
    "مثال: علی رضایی"
)

ASK_NAME = "لطفاً نام و نام خانوادگی خود را وارد کنید.\n\nمثال: علی رضایی"

NAME_INVALID = (
    "⚠️ لطفاً یک نام معتبر وارد کنید (فقط حروف و فاصله، حداقل ۳ حرف).\n\n"
    "مثال: علی رضایی"
)

NAME_SAVED = "✅ ثبت‌نام شما با موفقیت انجام شد، {full_name} جان!"

MENU_TITLE = "برای ثبت حضور یکی از گزینه‌های زیر را انتخاب کنید:"

ERROR_GENERIC = "⚠️ خطایی رخ داد. لطفاً کمی بعد دوباره تلاش کنید."
DB_TEMP_ERROR = "⚠️ اتصال به دیتابیس موقتاً برقرار نیست. لطفاً کمی بعد دوباره تلاش کنید."

# ---- check-in flow ----
CHECKIN_ASK = "👤 نام: {full_name}\n\nآیا می‌خواهید حضور خود را ثبت کنید؟"

CHECKIN_CANCELED = "❌ ثبت حضور لغو شد."

CHECKIN_SENT = (
    "✅ درخواست حضور شما ارسال شد و در انتظار تأیید ادمین است.\n\n"
    "📅 تاریخ: {date}\n"
    "⏰ ساعت: {time}"
)

CHECKIN_ALREADY_TODAY = "⚠️ حضور شما برای امروز قبلاً ثبت شده است."

CHECKIN_PENDING_TODAY = (
    "⏳ درخواست حضور امروز شما در حال بررسی است.\n"
    "لطفاً منتظر بمانید."
)

CHECKIN_APPROVED_USER = (
    "✅ حضور شما با موفقیت ثبت شد.\n\n"
    "📅 تاریخ: {date}\n"
    "⏰ ساعت: {time}"
)

CHECKIN_REJECTED_USER = "❌ درخواست حضور شما تأیید نشد."

CHECKIN_REJECTED_WITH_REASON = (
    "❌ درخواست حضور شما تأیید نشد.\n\n"
    "📝 دلیل: {reason}"
)

MANUAL_ADD_USER = "✅ حضور شما برای امروز توسط ادمین آموزشگاه ثبت شد."

ATTENDANCE_DELETED_USER = "⚠️ حضور امروز شما توسط ادمین حذف/اصلاح شد."

# ---- user views ----
MY_INFO = (
    "👤 اطلاعات من\n\n"
    "📛 نام: {full_name}\n"
    "🆔 Telegram ID: {telegram_id}\n"
    "🔗 یوزرنیم: {username}\n"
    "📅 عضویت از: {created_at}"
)

MY_STATUS = (
    "📋 وضعیت حضور من\n\n"
    "امروز: {today}\n"
    "آخرین حضور: {last}\n"
    "تعداد کل حضورها: {total}"
)

# ---- group announcement ----
GROUP_ANNOUNCEMENT = (
    f"{SEPARATOR}\n\n"
    "✅ حضور ثبت شد\n\n"
    "👤 نام: {full_name}\n\n"
    "📅 تاریخ: {date}\n"
    "⏰ ساعت: {time}\n\n"
    "🟢 وضعیت: حاضر\n\n"
    f"{SEPARATOR}"
)

# ---- admin ----
ADMIN_ONLY = "⛔ این دستور فقط برای ادمین‌های بات فعال است."
ACCESS_DENIED = "⛔ شما به این بخش دسترسی ندارید."

ADMIN_PANEL_TITLE = "👨‍💼 پنل مدیریت\n\nیک گزینه را انتخاب کنید:"

ADMIN_NEW_REQUEST = (
    "🔔 درخواست جدید حضور\n\n"
    "👤 نام: {full_name}\n"
    "🆔 Telegram ID: {telegram_id}\n"
    "📅 تاریخ: {date}\n"
    "⏰ ساعت: {time}\n\n"
    "⏳ شناسه درخواست: #{request_id}"
)

ADMIN_PENDING_EMPTY = "📋 درخواستی در انتظار تأیید نیست."
ADMIN_PENDING_HEADER = "📋 درخواست‌های در انتظار تأیید (جدیدترین‌ها):"
ADMIN_PENDING_MORE = "\n\n… و {count} درخواست در انتظار دیگر."

ADMIN_TODAY_EMPTY = "👥 امروز هنوز حضوری ثبت نشده است."
ADMIN_TODAY_HEADER = "👥 حاضرین امروز ({count} نفر):\n\n{list}"

ADMIN_ASK_SEARCH = "🔍 نام کاربر (یا Telegram ID) را بفرستید:"
ADMIN_ASK_MANUAL = "➕ نام کاربری که حضورش باید دستی ثبت شود را بفرستید:"
ADMIN_ASK_DELETE = "❌ نام کاربری که حضور امروزش باید حذف شود را بفرستید:"
ADMIN_ASK_REJECT_REASON = (
    "📝 دلیل رد این درخواست را بنویسید، یا دکمه «رد بدون دلیل» را بزنید:"
)

ADMIN_NO_USER_FOUND = "🔍 کاربری با این مشخصات یافت نشد."
ADMIN_MULTIPLE_USERS = "چند کاربر با این نام یافت شد. منظورتان کدام است؟"
ADMIN_NO_ATTENDANCE_TODAY = "⚠️ این کاربر برای امروز حضور ثبت‌شده‌ای ندارد."

ADMIN_SETTINGS = (
    "⚙️ تنظیمات و آمار\n\n"
    "🌍 Timezone: {timezone}\n"
    "👥 گروه آموزشگاه: {group}\n"
    "👑 تعداد ادمین‌ها: {admins}\n"
    "🧲 Self-ping: {self_ping}\n\n"
    "👥 کاربران ثبت‌نام‌شده: {users}\n"
    "✅ کل حضورها: {attendances}\n"
    "⏳ درخواست‌های در انتظار: {pending}\n"
    "🗄 وضعیت دیتابیس: {database}"
)

GROUP_MESSAGE_FAILED = (
    "⚠️ پیام حضور در گروه آموزشگاه ارسال نشد!\n"
    "لطفاً بررسی کنید که ربات عضو گروه باشد و GROUP_CHAT_ID درست تنظیم شده باشد."
)
GROUP_NOT_CONFIGURED = (
    "⚠️ GROUP_CHAT_ID تنظیم نشده است؛ پیام گروه ارسال نشد.\n"
    "آن را در تنظیمات سرویس (Environment Variables) مقداردهی کنید."
)
