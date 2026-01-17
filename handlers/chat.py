from aiogram import Router
from aiogram.types import Message
from deepseek.deepseek import ask_deepseek
from deepseek.limits import RateLimiter
from utils.logger import logger
from deepseek.context import UserContext

router = Router()
rate_limiter = RateLimiter()
context = UserContext(ttl=900, max_messages=5)

@router.message()
async def chat_handler(message: Message):
    user_id = message.from_user.id
    logger.info(f'User {user_id} sent a message: {message.text}')

    if not rate_limiter.is_allowed(user_id):
        await message.answer("🚫 Превышен лимит запросов. Пожалуйста, попробуйте позже.")
        return

    prevs = context.get(message.from_user.id)
    messages = [*prevs, {'role': 'user', 'content': message.text}] if prevs else [{'role': 'user', 'content': message.text}]
    
    try:
        answer = await ask_deepseek(messages)
        await message.answer(answer)

        context.add(user_id, 'user', message.text)
        context.add(user_id, 'assistant', answer)
        
    except Exception as e:
        logger.error(f"Error processing message from user {user_id}: {e}")
        await message.answer("🚫 Произошла ошибка. Пожалуйста, попробуйте позже.")