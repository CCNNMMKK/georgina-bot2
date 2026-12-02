import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters, ConversationHandler

TOKEN = os.getenv("BOT_TOKEN")
ASK_POST = 1

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("📝 New Post", callback_data="newpost")]]
    await update.message.reply_text(
        "هلا بيك ببوت جورجينا 💖\n\nدز /newpost حتى تنشر بوست جديد",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def newpost(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("دزلي نص البوست، او صورة مع نص 👇")
    return ASK_POST

async def receive_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        await update.message.reply_photo(update.message.photo[-1].file_id, caption=update.message.caption or "بوست جديد من جورجينا 💖")
    else:
        await update.message.reply_text(f"تم نشر بوستك ✅\n\n{update.message.text}")
    await update.message.reply_text("اذا تريد بوست ثاني دز /newpost")
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("تم الالغاء ❌")
    return ConversationHandler.END

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    conv = ConversationHandler(
        entry_points=[CommandHandler("newpost", newpost)],
        states={ASK_POST: [MessageHandler(filters.TEXT | filters.PHOTO, receive_post)]},
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(conv)
    print("Georgina Bot Started...")
    app.run_polling()

if __name__ == "__main__":
    main()
