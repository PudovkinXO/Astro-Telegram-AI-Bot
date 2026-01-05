from aiogram import Bot, Dispatcher
from config import bot_token

def create_bot():
    bot = Bot(token=bot_token)
    dp = Dispatcher()

    dp.run_polling(bot)