from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8523956509:AAFUpwahrlwDxmg2zsP2rt10y2hBqd224Ek"
SMARTLINK = "https://omg10.com/4/10228167"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🔞 VER VIDEO COMPLETO AHORA 🔥", url=SMARTLINK)]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "⚠️ CONTENIDO EXCLUSIVO 18+\n\n"
        "Video sin censura disponible por tiempo limitado.\n"
        "Más de 2,000 personas ya lo vieron hoy 😈\n\n"
        "Haz clic abajo antes de que lo eliminen 👇",
        reply_markup=reply_markup
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
