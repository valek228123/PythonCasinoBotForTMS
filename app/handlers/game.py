import asyncio

from aiogram import Bot, F, Router, types
from aiogram.fsm.context import FSMContext

from ..callbacks.game import (
    basket_callback,
    bowling_callback,
    darts_callback,
    dice_callback,
    football_callback,
    slot_machine_callback,
)
from ..callbacks.general import play_games_callback
from ..constants import EMOJI_MAP
from ..keyboards.game import game_keyboard
from ..keyboards.general import cancel_keyboard
from ..services.game import slots_game
from ..services.users import get_user_by_id, none_find_user
from ..states.game import GameStates
from ..texts.game import CHOOSING_BIT_SIZE_TEXT, START_GAME_TEXT
from ..validation.game import validate_slot

route = Router()


@route.callback_query(F.data == play_games_callback)
async def play_games_callback(callback_data: types.CallbackQuery):
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    await callback_data.message.answer(
        text=START_GAME_TEXT.format(balance=user.balance), reply_markup=game_keyboard()
    )
    await callback_data.answer()


@route.callback_query(
    F.data.in_(
        [
            darts_callback,
            football_callback,
            bowling_callback,
            basket_callback,
            dice_callback,
            slot_machine_callback,
        ]
    )
)
async def slots_callback(callback_data: types.CallbackQuery, state: FSMContext, bot: Bot):
    await state.set_state(GameStates.write_amount)
    emoji = callback_data.data
    state_data = {"emoji": emoji, "start_msg_id": callback_data.message.message_id}
    await state.set_data(state_data)
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    await bot.edit_message_text(
        chat_id=callback_data.message.chat.id,
        message_id=state_data["start_msg_id"],
        text=CHOOSING_BIT_SIZE_TEXT.format(balance=user.balance),
        reply_markup=cancel_keyboard(),
    )
    await callback_data.answer()


@route.message(GameStates.write_amount)
async def message_callback(message: types.Message, state: FSMContext, bot: Bot):
    state_data = await state.get_data()
    emoji_callback = state_data["emoji"]
    emoji = EMOJI_MAP.get(emoji_callback)
    start_msg_id = state_data["start_msg_id"]
    await message.delete()
    user = await get_user_by_id(message.from_user.id)
    if user is None:
        await none_find_user(message)
        return
    is_valid, error_text, bet_amount = validate_slot(message.text, user.balance)
    if not is_valid:
        await bot.edit_message_text(
            text=error_text, chat_id=message.chat.id, message_id=start_msg_id, reply_markup=cancel_keyboard()
        )
        return
    await bot.delete_message(message.chat.id, start_msg_id)
    game_message = await bot.send_dice(chat_id=message.chat.id, emoji=emoji)
    end_text = await slots_game(emoji_callback, message.from_user.id, bet_amount, game_message.dice.value)
    await asyncio.sleep(4)
    msg = await bot.send_message(chat_id=message.chat.id, text=end_text)
    await asyncio.sleep(6)
    # await game_message.delete()
    # await msg.delete()
    await message.answer(text=START_GAME_TEXT.format(balance=user.balance), reply_markup=game_keyboard())

    await state.clear()
