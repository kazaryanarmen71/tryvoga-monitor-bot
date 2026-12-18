import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ALARM_API_KEY = os.getenv("ALARM_API_KEY")

DB_PATH = os.getenv("DB_PATH")