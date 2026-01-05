import aiohttp
import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

DEEPSEEK_KEY = os.getenv('DEEPSEEK_KEY')
url = "https://api.deepseek.ai/v1/chat/completions"

async def ask_deepseek(prompt: str) -> str:
    if not DEEPSEEK_KEY:
        raise RuntimeError('DEEPSEEK_KEY is not set in environment variables.')
    
    headers = {
        'Authorization': f'Bearer {DEEPSEEK_KEY}',
        'Content-Type': 'application/json'
    }

    payload = {
        'model': 'deepseek-chat',
        'messages': [
            {'role': 'system', 
             'content': '''Ты астрологический ассистент Telegram-бота.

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
                raise RuntimeError(f'Error from DeepSeek API: {response.status}')
            data = await response.json()
            return data['choices'][0]['message']['content']
