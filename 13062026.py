import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = "YOUR_TELEGRAM_BOT_API_TOKEN"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "👋 Welcome to the Echo Bot!\n\n"
        "Commands:\n"
        "- /start → Welcome message\n"
        "- /help → List of commands\n"
        "- /echo <message> → Echo your message"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📖 Available commands:\n"
        "/start - Welcome message\n"
        "/help - Show this help\n"
        "/echo <message> - Echo back your message"
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if context.args:
        message = " ".join(context.args)
        await update.message.reply_text(f"🔁 {message}")
    else:
        await update.message.reply_text("⚠️ Please provide a message after /echo")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("❓ Unknown command. Try /help.")

def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("echo", echo))
    application.add_handler(MessageHandler(filters.COMMAND, unknown))
    application.run_polling()

if __name__ == "__main__":
    main()