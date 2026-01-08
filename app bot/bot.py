from aiogram import Bot, Dispatcher
from config import bot_token
from handlers import start, chat, callbacks

def create_bot():
    bot = Bot(token=bot_token)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(chat.router)
    dp.include_router(callbacks.router)

    dp.run_polling(bot)