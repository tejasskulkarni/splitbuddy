from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
from voice_from_file import speech_to_text
from parser import parse_bill_text
from final_split import calculate_final_split
import os

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError("Telegram bot token not found")

MY_NAME = "Tejas"
ALL_PEOPLE = ["Tejas", "Amit", "Rahul"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SplitBuddy is live 🎉\nSend me a voice note to split the bill"
    )

from telegram import Update
from telegram.ext import ContextTypes

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        # Download voice
        voice = update.message.voice
        file = await context.bot.get_file(voice.file_id)
        await file.download_to_drive("voice.ogg")

        # Convert to text
        text = speech_to_text("voice.ogg")

        # Parse items and consumers safely
        items, consumers = parse_bill_text(text, MY_NAME, ALL_PEOPLE)

        # Temporary total bill
        TOTAL_BILL = 1680
        result = calculate_final_split(items, consumers, TOTAL_BILL)

        # Build reply
        reply = "🍽 Split Buddy Result\n\n"
        for person, amount in result.items():
            reply += f"{person}: ₹{amount}\n"

        # Send reply
        await update.message.reply_text(reply)

    except Exception as e:
        # Friendly fallback if parsing fails
        await update.message.reply_text(
            "😅 I understood your voice, but couldn’t parse the bill.\n"
            "Please mention items with prices, like:\n"
            "👉 Tejas had pizza 400, Amit had burger 300"
        )
        print("ERROR in handle_voice:", e)


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))

    print("🤖 SplitBuddy running...")
    app.run_polling()

if __name__ == "__main__":
    main()

