from aiogram import Bot, Dispatcher
from app.config import bot_token
from handlers import start, chat
from utils.antispam import AntiSpamMiddleware

def create_bot():
    bot = Bot(token=bot_token)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(chat.router)

    dp.message.middleware(AntiSpamMiddleware(cooldown=4.0, mute_time=10.0))

    return bot, dp