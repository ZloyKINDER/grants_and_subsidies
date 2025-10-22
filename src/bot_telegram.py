import os
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler

from src.perplexity_api import get_response

load_dotenv()

TOKEN = os.getenv('TELEGRAM_TOKEN')
GROUP_CHAT_ID = os.getenv('GROUP_CHAT_ID')

MAX_LEN = 4000

def split_message(text: str):
    for i in range(0, len(text), MAX_LEN):
        yield text[i:i+MAX_LEN]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Запустить функцию ⚡", callback_data="run_function")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Привет! Нажми кнопку ниже 👇", reply_markup=reply_markup)

async def periodic_task(context: ContextTypes.DEFAULT_TYPE):
    try:
        result = await get_response()
        for part in split_message(result):
            await context.bot.send_message(chat_id=GROUP_CHAT_ID, text=part)
    except Exception as e:
        await context.bot.send_message(chat_id=GROUP_CHAT_ID, text=f"⚠️ Ошибка: {e}")

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "run_function":
        processing_keyboard = InlineKeyboardMarkup(
            [[InlineKeyboardButton("⏳ Обработка...", callback_data="processing_disabled")]]
        )
        await query.edit_message_text(
            text="Запрос обрабатывается, пожалуйста подождите...",
            reply_markup=processing_keyboard
        )

        try:
            result = await get_response()
            for part in split_message(result):
                await query.message.reply_text(part)
        except Exception as e:
            await query.message.reply_text(f"⚠️ Ошибка при получении данных: {e}")

        keyboard = [
            [InlineKeyboardButton("Запустить функцию ⚡", callback_data="run_function")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.message.reply_text("Можешь попробовать снова 👇", reply_markup=reply_markup)


def main():
    print("Бот запускается...")
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    # JobQueue можно настроить через post_init
    async def on_startup(app: Application):
        app.job_queue.run_repeating(periodic_task, interval=14 * 24 * 60 * 60, first = 5)

    app.post_init = on_startup

    # PTB 20+: запускаем бота вместе с JobQueue
    app.run_polling()
    print("Готов к работе")

if __name__ == "__main__":
    main()
