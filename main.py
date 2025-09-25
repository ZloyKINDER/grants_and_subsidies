# from telegram import  Update, InlineKeyboardButton, InlineKeyboardMarkup
# from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler
# from src.bot_telegram import button_handler, periodic_task, start
# import os
# from dotenv import load_dotenv
#
#
# load_dotenv()
#
# TOKEN = os.getenv('TELEGRAM_TOKEN')
#
#
# def main():
#     app = Application.builder().token(TOKEN).build()
#
#     app.add_handler(CommandHandler("start", start))
#
#     app.add_handler(CallbackQueryHandler(button_handler))
#     # app.add_handler(MessageHandler(filters.ALL, print_chat_id))
#
#     async def on_startup(app: Application):
#         # через run_repeating: каждые 5 минут, первый запуск через 10 секунд
#         app.job_queue.run_repeating(periodic_task, interval=10 * 6 * 60 * 7)
#
#     app.post_init = on_startup
#
#     print("Бот запущен...")
#     app.run_polling()
#
#
# if __name__ == "__main__":
#    main()