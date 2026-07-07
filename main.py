import asyncio

from aiogram import Dispatcher

from app.config import BOT
from app.db.connector import async_engine
from app.models import Base


async def create_db(engine):
   async with engine.begin() as conn:
       await conn.run_sync(Base.metadata.create_all)

async def start_bot():
    dp = Dispatcher()

    await dp.start_polling(BOT)

async def main():
    await create_db(async_engine)
    await start_bot()

if __name__ == 'main.py':
    asyncio.run(main())