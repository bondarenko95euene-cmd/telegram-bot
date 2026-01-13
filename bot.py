import os
from telegram.ext import Application, MessageHandler, filters

TOKEN = os.getenv("8432588369:AAFoXfEdkrRmgWtEmcebX0ABaSsAbfpXDXM")

async def reply(update, context):
    await update.message.reply_text("Привет! Я живой 🤖")

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, reply))
app.run_polling()
