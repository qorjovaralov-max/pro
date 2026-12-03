import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

# ==========================================
# SOZLAMALAR: TOKEN VA SAYT LINKINI KIRITING
# ==========================================
TOKEN = "9248868883:AAG2BaKLIc4uOTTOGHaIG0ZuwB5-GCfG_nI"
WEB_APP_URL = "https://sizning-saytingiz-linki.com"  # Saytingiz internetga yuklangan linki (masalan, Vercel yoki Netlify linki)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    
    # Tugmalar yaratish
    keyboard = [
        [InlineKeyboardButton("🚀 CodePro Akademiyasiga kirish", web_app=WebAppInfo(url=WEB_APP_URL))],
        [InlineKeyboardButton("👨‍💻 Admin bilan bog'lanish", url="https://t.me/Uroqov_umidjon")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Foydalanuvchini kutib olish va ID sini ko'rsatish
    await update.message.reply_html(
        f"Assalomu alaykum, <b>{user.first_name}</b>!\n\n"
        f"🌟 <b>CodePro Online Akademiyasi</b> rasmiy botiga xush kelibsiz!\n"
        f"Akademiyada o'qish va ro'yxatdan o'tish uchun quyidagi tugmani bosing:\n\n"
        f"<i>(Sizning Telegram ID raqamingiz: <code>{user.id}</code>)</i>",
        reply_markup=reply_markup
    )

def main():
    # Botni ishga tushirish
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    
    print("CodePro Telegram boti muvaffaqiyatli ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
from flask import Flask
import threading

app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = threading.Thread(target=run)
    t.start()

# Botni ishga tushirishdan oldin bu funksiyani chaqirasiz
keep_alive()
