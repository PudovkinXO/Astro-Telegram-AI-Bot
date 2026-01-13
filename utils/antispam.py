import time
from aiogram import BaseMiddleware
from aiogram.types import Message
from typing import Callable, Awaitable, Any, Dict

class AntiSpamMiddleware(BaseMiddleware):
    def __init__(self, cooldown: float = 4.0, mute_time: float = 10.0):
        self.cooldown = cooldown
        self.mute_time = mute_time

        self.last_message: Dict[int, float] = {}
        self.warned: Dict[int, bool] = {}
        self.muted_until: Dict[int, float] = {}

    async def __call__(self, handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]], event: Message, data: Dict[str, Any]):
        user_id = event.from_user.id
        now = time.time()

        mute_until = self.muted_until.get(user_id)
        if mute_until and now < mute_until:
            return
        
        last_time = self.last_message.get(user_id)

        if last_time and (now - last_time) < self.cooldown:
            if not self.warned.get(user_id):
                self.warned[user_id] = True

                await event.reply("Пожалуйста, не спамьте сообщениями.")
                return 
            
            self.muted_until[user_id] = now + self.mute_time
            self.warned[user_id] = False

            await event.answer(f'🚫 Слишком много сообщений. Я замолкаю на {int(self.mute_time)} секунд')
            return
        
        self.warned[user_id] = False
        self.last_message[user_id] = now

        return await handler(event, data)