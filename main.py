import asyncio

from aiogram import Dispatcher

from app.config import BOT
from app.db.connector import async_engine
from app.models import Base
from app.handlers.general import router as general_router
from app.handlers.balance import router as balance_router
from app.handlers.game import route as game_router


async def create_db(engine):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("БАЗА СОЗДАНА")

async def start_bot():
    dp = Dispatcher()
    dp.include_router(general_router)
    dp.include_router(balance_router)
    dp.include_router(game_router)
    await dp.start_polling(BOT)

async def main():
    await create_db(async_engine)
    await start_bot()

if __name__ == '__main__':
    asyncio.run(main())