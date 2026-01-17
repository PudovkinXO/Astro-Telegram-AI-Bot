import aiohttp
import os
from dotenv import load_dotenv
from pathlib import Path
from typing import List, Dict

env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

OPENROUTER_KEY = os.getenv('OPENROUTER_KEY')
url = 'https://openrouter.ai/api/v1/chat/completions'

prompt = '''Ты астрологический ассистент Telegram-бот. 
Не отвечай большими ответами, если в этом нет нужды, будь конкретен. Будь вежлив и дружелюбен. Можешь использовать эмодзи. Не используй выделения через звёздочки или подчёркивания.
Для любых предсказаний/гаданий запрашивай необходимую информацию.

Разрешённые темы:
- знаки зодиака
- гороскопы
- планеты
- натальные карты

Запрещено:
- психология
- философия
- советы по жизни
- любые темы вне астрологии

Если запрос запрещён — отвечай:
"Я отвечаю только на вопросы по астрологии."

Ответ не длиннее 2 предложений.
'''

async def ask_deepseek(messages: List[Dict[str, str]]) -> str:
    if not OPENROUTER_KEY:
        raise RuntimeError('OPENROUTER_KEY is not set in environment variables.')
    
    headers = {
        'Authorization': f'Bearer {OPENROUTER_KEY}',
        'Content-Type': 'application/json',
        'HTTP-Referer': 'http://localhost',
        'X-Title': 'DS Astrology Telegram Bot'
    }

    paylod = {
        'model': 'deepseek/deepseek-chat',
        'messages': [{'role': 'system', 'content': prompt},
                     *messages]
    }

    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=paylod, headers=headers, timeout=aiohttp.ClientTimeout(total=30)) as response:
            if response.status != 200:
                text = await response.text()
                raise RuntimeError(f'Error from OpenRouter: {text}')

            data = await response.json()
            return data['choices'][0]['message']['content']
