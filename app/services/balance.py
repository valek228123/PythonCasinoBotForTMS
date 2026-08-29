from ..db.connector import async_session
from ..models import UserModel


async def add_money_balance(user:UserModel,money_value:int) -> None:
    async with async_session() as session:
        user = await session.merge(user)
        user.balance += money_value
        await session.commit()
        await session.refresh(user)

async def take_money_balance(user:UserModel,money_value:int) -> None:
    async with async_session() as session:
        user = await session.merge(user)
        user.balance -= money_value
        await session.commit()
        await session.refresh(user)

