import os

from aiogram import Bot
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN","")
DB_URL = os.getenv("DB_URL","")
BOT = Bot(token=BOT_TOKEN)

