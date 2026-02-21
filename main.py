import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from deep_translator import GoogleTranslator

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

translator = GoogleTranslator(source='en', target='de')

def rewrite_text(text):
    translated = translator.translate(text)
    
    # "Sie" automatisch ersetzen
    translated = translated.replace("Sie", "du")
    translated = translated.replace("Ihnen", "dir")
    
    return translated

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    reply = rewrite_text(text)
    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, handle_message))
app.run_polling()