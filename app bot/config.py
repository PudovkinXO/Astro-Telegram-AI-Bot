import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

bot_token = os.getenv('BOT_TOKEN')
token_limit = 500