from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "🔮 Я астрологический ассистент.\n\n"
        "Ты можешь задать любой вопрос по астрологии:\n"
        "— гороскопы\n"
        "— знаки зодиака\n"
        "— планеты и их влияние\n\n"
        "Если хочешь прогноз, напиши сразу:\n"
        "дата рождения, время, место и период.\n\n"
        "Просто напиши свой вопрос 👇"
    )