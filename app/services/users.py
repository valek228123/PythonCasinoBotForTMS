from aiogram import types
from sqlalchemy import select

from ..db.connector import async_session
from ..models import UserModel
from ..texts.general import NON_REGISTERED_TEXT


async def get_user_by_id(id_: int) -> UserModel | None:
    user = select(UserModel).where(UserModel.id == id_)
    async with async_session() as session:
        result = await session.execute(user)

    return result.scalar()


async def create_user(tg_id: int, username: str, balance: int = 0) -> UserModel:
    user = UserModel(id=tg_id, username=username, balance=balance)
    async with async_session() as session:
        session.add(user)
        await session.commit()
        await session.refresh(user)
    return user


async def none_find_user(message: types.Message) -> None:
    await  message.answer(text= NON_REGISTERED_TEXT)