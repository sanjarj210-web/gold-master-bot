import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟡 GOLD MASTER BOT\n\n"
        "XAUUSD grafik tahlil yordamchisi.\n\n"
        "Grafik rasmini yuboring. "
        "Men trend, support, resistance va retestni "
        "o‘quv maqsadida tushuntirishga yordam beraman."
    )


async def photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Grafik rasmini oldim!\n\n"
        "Hozircha avtomatik AI tahlili ulanmagan. "
        "Keyingi bosqichda uni ulaymiz."
    )


async def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, photo))

    print("Gold Master Bot ishga tushdi!")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await app.updater.stop()
    await app.stop()
    await app.shutdown()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
