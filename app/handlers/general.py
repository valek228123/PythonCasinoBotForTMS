import asyncio

from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from ..callbacks.general import cancel_callback
from ..keyboards.general import create_start_keyboard
from ..services.users import create_user, get_user_by_id, none_find_user
from ..texts.general import START_TEXT

router = Router()


@router.message(Command("start"))
async def start(message: types.Message):
    from_user = message.from_user
    if from_user is None:
        return

    user = await get_user_by_id(from_user.id)
    if user is None:
        user = await create_user(tg_id=from_user.id, username=from_user.username)
    await message.answer(text=START_TEXT.format(balance=user.balance), reply_markup=create_start_keyboard())


@router.message(Command("register"))
async def register(message: types.Message):
    from_user = message.from_user
    user = await get_user_by_id(from_user.id)
    if user is None:
        await create_user(tg_id=from_user.id, username=from_user.username)
        await message.answer(text="Вы успешно заригестрированые ✅")
        return
    else:
        await message.answer(text="Вы уже были зарегистрированы 🍔")
        return

@router.callback_query(F.data == cancel_callback)
async def cancel(callback_data: types.CallbackQuery,state: FSMContext):
    await state.clear()
    await callback_data.message.edit_text("Отмена действия")
    await callback_data.answer()
    await asyncio.sleep(5)
    await callback_data.message.delete()
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    await callback_data.message.answer(text=START_TEXT.format(balance=user.balance), reply_markup=create_start_keyboard())

