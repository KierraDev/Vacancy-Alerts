import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
SEARCH_KEYWORD = os.getenv("SEARCH_KEYWORD", "Python")
SEARCH_AREA = int(os.getenv("SEARCH_AREA", "1"))
MIN_SALARY = int(os.getenv("MIN_SALARY", "100000"))
