import aiohttp
import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

OPENROUTER_KEY = os.getenv('OPENROUTER_KEY')
url = 'https://openrouter.ai/api/v1/chat/completions'

async def ask_deepseek(prompt: str) -> str:
    if not OPENROUTER_KEY:
        raise RuntimeError('OPENROUTER_KEY is not set in environment variables.')
    
    headers = {
        'Authorization': f'Bearer {OPENROUTER_KEY}',
        'Content-Type': 'application/json',
        'HTTP-Referer': 'http://localhost',
        'X-Title': 'DS Astrology Telegram Bot'
    }

    payload = {
        'model': 'deepseek/deepseek-chat',
        'messages': [
            {'role': 'system', 
             'content': '''Ты астрологический ассистент Telegram-бот. Отвечай кратко и по делу. Будь вежлив и дружелюбен. Можешь использовать эмодзи.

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
            },
            {'role': 'user', 
             'content': prompt
            }
        ]
    }

    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=payload, headers=headers, timeout=aiohttp.ClientTimeout(total=30)) as response:
            if response.status != 200:
                raise RuntimeError(f'Error from OpenRouter API: {response.status}')
            data = await response.json()
            return data['choices'][0]['message']['content']
