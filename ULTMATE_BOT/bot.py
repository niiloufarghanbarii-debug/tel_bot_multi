from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import json, os, datetime

# تنظیمات
TOKEN = "8254536621:AAFEeVrfExr2y8ANUJWKfS0AvsL6CslkCWw"
ADMIN_ID = l.naz ghanbarii  # آیدی تلگرام شما
ADMIN_USERNAME = "Lnaz_ghanbarii"

# دیتابیس ساده
DB_FILE = "database.json"
if not os.path.exists(DB_FILE):
    db = {"users": {}, "shop": {"VIP": "50K", "MVP": "100K", "LEGEND": "200K"}}
    json.dump(db, open(DB_FILE,"w"))
else:
    db = json.load(open(DB_FILE,"r"))

def save_db():
    json.dump(db, open(DB_FILE,"w"))

def register(user):
    uid = str(user.id)
    if uid not in db["users"]:
        db["users"][uid] = {"name": user.first_name, "joined": str(datetime.datetime.now())}
        save_db()

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    register(update.message.from_user)
    keyboard = [
        [InlineKeyboardButton("🎮 معرفی سرور SMP", callback_data="intro")],
        [InlineKeyboardButton("💎 خرید رنک", callback_data="buy")],
        [InlineKeyboardButton("👑 عضویت تیم مدیریتی", callback_data="staff")]
    ]
    await update.message.reply_text("به بات SMP خوش آمدید!", reply_markup=InlineKeyboardMarkup(keyboard))

# مدیریت دکمه‌ها
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user = query.from_user
    uid = str(user.id)
    register(user)

    # معرفی سرور
    if query.data=="intro":
        await query.message.reply_text("🎮 سرور SMP:\nIP: mc.yourserver.com\nVersion:1.20+\n24/7")

    # خرید رنک
    elif query.data=="buy":
        keyboard = [
            InlineKeyboardButton(f"{r} - {db['shop'][r]}", callback_data=f"rank_{r}") 
            for r in db["shop"]
        ]
        await query.message.reply_text("رنک مورد نظر خود را انتخاب کنید:", reply_markup=InlineKeyboardMarkup([keyboard]))

    # ارسال رنک انتخابی به ادمین
    elif query.data.startswith("rank_"):
        rank = query.data.split("_")[1]
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"درخواست خرید رنک\nکاربر: @{user.username}\nID: {uid}\nRank: {rank}"
        )
        await query.message.reply_text("درخواست شما برای ادمین ارسال شد ✅")

    # عضویت تیم مدیریتی
    elif query.data=="staff":
        keyboard=[[InlineKeyboardButton("ارتباط با ادمین", url=f"https://t.me/{lnaz_ghanbarii}")]]
        await query.message.reply_text("برای عضویت در تیم مدیریتی روی دکمه زیر کلیک کنید:", reply_markup=InlineKeyboardMarkup(keyboard))

# اجرا
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("SMP BOT RUNNING")
app.run_polling()