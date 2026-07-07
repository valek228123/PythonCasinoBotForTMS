import asyncio
import types
from aiogram import Router, F, Bot
from aiogram.filters import callback_data
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from ..callbacks.general import balans_callback
from ..callbacks.balance import withdrawal_money_callback, deposit_money_callback, success_submit_deposit_callback, success_submit_withdrawal_callback
from ..texts.balance import BALANS_TEXT, SUBMIT_DEPOSIT_TEXT, START_DEPOSIT_TEXT, END_DEPOSIT_TEXT,START_WITHDRAW_TEXT,SUBMIT_WITHDRAW_TEXT,END_WITHDRAW_TEXT
from ..keyboards.balance import balance_keyboard, submit_deposit_balance_keyboard,submit_withdrawal_balance_keyboard
from ..keyboards.general import cancel_keyboard
from ..states.balance import DepositBalanceStates,WithdrawalBalanceStates
from ..services.users import get_user_by_id, none_find_user
from ..services.balance import add_money_balance,take_money_balance
from ..validation.balance import validate_deposit,validate_withdrawal

router = Router()


@router.callback_query(F.data == balans_callback)
async def balans_callback(callback_data: types.CallbackQuery, state: FSMContext):
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    msg = await callback_data.message.answer(text=BALANS_TEXT.format(balance=user.balance),
                                             reply_markup=balance_keyboard())
    state_date = {"start_msg_id": msg.message_id}
    await state.set_data(state_date)
    # await callback_data.message.delete()
    await callback_data.answer()


@router.callback_query(F.data == deposit_money_callback)
async def deposit_money_start(callback_data: types.CallbackQuery, state: FSMContext, bot: Bot):
    state_data = await state.get_data()
    old_msg_id = state_data["start_msg_id"]
    await state.set_data(state_data)
    await state.set_state(DepositBalanceStates.deposit)
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    await bot.edit_message_text(chat_id=callback_data.message.chat.id,
                                message_id=old_msg_id,
                                text=START_DEPOSIT_TEXT.format(balance=user.balance),
                                reply_markup=cancel_keyboard())
    await callback_data.answer()


@router.message(DepositBalanceStates.deposit)
async def deposit_money_middle(message: Message, state: FSMContext, bot: Bot):
    state_data = await state.get_data()
    old_msg_id = state_data["start_msg_id"]
    await message.delete()
    is_valid, valid_text, deposit_value = validate_deposit(message.text)
    if not is_valid:
        await bot.edit_message_text(chat_id=message.chat.id, text=valid_text, message_id=old_msg_id,
                                reply_markup=cancel_keyboard())
        return
    await state.set_state(DepositBalanceStates.submit)

    user = await get_user_by_id(message.from_user.id)
    if user is None:
        await none_find_user(message)
        return

    # ДОБАВИТЬ ДЕПОЗИТ ДОБАВЛЕНИЕ В БАЗУ ТО ЕСТЬ СЕРВИС
    state_data["deposit_value"] = deposit_value
    await state.set_data(state_data)
    await bot.edit_message_text(chat_id=message.chat.id,
                                message_id=old_msg_id,
                                text=SUBMIT_DEPOSIT_TEXT.format(deposit=deposit_value,
                                                                new_balance=user.balance + deposit_value),
                                reply_markup=submit_deposit_balance_keyboard())


@router.callback_query(F.data == success_submit_deposit_callback, DepositBalanceStates.submit)
async def success_submit_deposit(callback_data: types.CallbackQuery, state: FSMContext, bot: Bot):
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    state_data = await state.get_data()
    deposit_value = state_data["deposit_value"]
    old_msg_id = state_data["start_msg_id"]
    await add_money_balance(user, deposit_value)
    await bot.edit_message_text(chat_id=callback_data.message.chat.id, message_id=old_msg_id,text=END_DEPOSIT_TEXT.format(balance=user.balance+deposit_value))

    await state.clear()
    await asyncio.sleep(5)
    await callback_data.answer()

    await bot.delete_message(chat_id=callback_data.message.chat.id, message_id=old_msg_id)






@router.callback_query(F.data == withdrawal_money_callback)
async def withdrawal_money_start(callback_data: types.CallbackQuery, state: FSMContext, bot: Bot):
    state_data = await state.get_data()
    old_msg_id = state_data["start_msg_id"]
    await state.set_data(state_data)
    await state.set_state(WithdrawalBalanceStates.withdrawal)
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    await bot.edit_message_text(chat_id=callback_data.message.chat.id,
                                message_id=old_msg_id,
                                text= START_WITHDRAW_TEXT.format(balance=user.balance),
                                reply_markup=cancel_keyboard())
    await callback_data.answer()


@router.message(WithdrawalBalanceStates.withdrawal)
async def withdrawal_money_middle(message: Message, state: FSMContext, bot: Bot):
    state_data = await state.get_data()
    old_msg_id = state_data["start_msg_id"]
    await message.delete()
    user = await get_user_by_id(message.from_user.id)
    if user is None:
        await none_find_user(message)
        return
    is_valid, valid_text, withdrawal_value = validate_withdrawal(message.text,user.balance)
    if not is_valid:
        await bot.edit_message_text(chat_id=message.chat.id, text=valid_text, message_id=old_msg_id,
                                reply_markup=cancel_keyboard())
        return
    await state.set_state(WithdrawalBalanceStates.submit)



    state_data["withdrawal_value"] = withdrawal_value
    await state.set_data(state_data)
    await bot.edit_message_text(chat_id=message.chat.id,
                                message_id=old_msg_id,
                                text=SUBMIT_WITHDRAW_TEXT.format(withdraw=withdrawal_value,
                                                                new_balance=user.balance - withdrawal_value),
                                reply_markup=submit_withdrawal_balance_keyboard())



@router.callback_query(F.data == success_submit_withdrawal_callback, WithdrawalBalanceStates.submit)
async def success_submit_withdrawal(callback_data: types.CallbackQuery, state: FSMContext, bot: Bot):
    user = await get_user_by_id(callback_data.from_user.id)
    if user is None:
        await none_find_user(callback_data.message)
        return
    state_data = await state.get_data()
    withdrawal_value = state_data["withdrawal_value"]
    old_msg_id = state_data["start_msg_id"]
    await take_money_balance(user, withdrawal_value)
    await bot.edit_message_text(chat_id=callback_data.message.chat.id, message_id=old_msg_id,text=END_WITHDRAW_TEXT.format(balance=user.balance-withdrawal_value))

    await state.clear()
    await asyncio.sleep(5)
    await callback_data.answer()

    await bot.delete_message(chat_id=callback_data.message.chat.id, message_id=old_msg_id)