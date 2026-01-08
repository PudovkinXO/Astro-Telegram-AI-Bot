from aiogram import Router
from aiogram.types import Message
from deepseek.deepseek import ask_deepseek
from deepseek.limits import RateLimiter
from utils.logger import logger

router = Router()
rate_limiter = RateLimiter()

@router.message()
async def chat_handler(message: Message):
    user_id = message.from_user.id
    logger.info(f'User {user_id} sent a message: {message.text}')

    try:
        if not rate_limiter.is_allowed(user_id):
            await message.answer("🚫 Превышен лимит запросов. Пожалуйста, попробуйте позже.")
            return
        
        answer = await ask_deepseek(message.text)
        await message.answer(answer)

    except Exception as e:
        logger.error(f"Error processing message from user {user_id}: {e}")
        await message.answer("🚫 Произошла ошибка. Пожалуйста, попробуйте позже.")