# Astrology Telegram Bot (DeepSeek / OpenRouter) RU version

An asynchronous Telegram bot that answers astrology-related questions using an LLM (DeepSeek (free) via OpenRouter).
The bot supports short-term conversational memory, rate limiting, and strict topic control.

# Features

- Astrology-only responses

- Short-term conversation memory (context)

- Anti-spam & rate limiting

- Asynchronous architecture (aiogram, aiohttp)

- Secure API key management via .env

- Clean and modular project structure

# Tech Stack

Python 3.10+

aiogram 3

aiohttp

OpenRouter API (DeepSeek Chat)

python-dotenv

Install dependencies
pip install -r requirements.txt

# Environment variables

Create a .env file in the project root:
``
BOT_TOKEN=your_telegram_bot_token
``
``
OPENROUTER_KEY=your_openrouter_api_key``
# Run the bot
In bash console:
``
python -m app.main
``

# Conversation Memory

The bot stores recent conversation history in memory:

- TTL: 15 minutes

- Max messages: 5 user/assistant pairs


This allows users to:

ask follow-up questions

continue the dialogue without restarting


# Topic Restrictions

The bot strictly responds only to astrology-related topics.

Allowed topics:

- zodiac signs

- horoscopes

- planets

- natal charts

- Forbidden topics:

- psychology

- philosophy

- life advice

- any non-astrology subjects


# Anti-Spam Protection

- Request rate limiting

- Warning on excessive usage

- Temporary ignore/block on repeated violations

# Possible Improvements

- Redis for persistent context storage

- Database integration (SQLite / PostgreSQL)

- Inline buttons for guided forecasts

- Context summarization to reduce token usage

- Webhook-based deployment
