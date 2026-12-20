import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
TOKEN = os.getenv("BOT_TOKEN")
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🦷 CAD DENTAL\n\n"
        "Buyurtmalar boshqaruv tizimiga xush kelibsiz!\n\n"
        "/neworder - Yangi buyurtma\n"
        "/orders - Buyurtmalar\n"
        "/help - Yordam"
    )
async def neworder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 Yangi buyurtma yaratish bo‘limi tez orada ishga tushadi."
    )
async def orders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📦 Buyurtmalar ro‘yxati hozircha bo‘sh.")
async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("neworder", neworder))
    app.add_handler(CommandHandler("orders", orders))
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await app.updater.idle()
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
