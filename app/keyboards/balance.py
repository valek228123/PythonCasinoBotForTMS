from aiogram.utils.keyboard import InlineKeyboardButton, InlineKeyboardMarkup

from ..callbacks.balance import (
    deposit_money_callback,
    success_submit_deposit_callback,
    success_submit_withdrawal_callback,
    withdrawal_money_callback,
)
from ..callbacks.general import cancel_callback


def balance_keyboard():
    # keyboard = InlineKeyboardBuilder()
    # keyboard.add(InlineKeyboardButton(text="Вывод средств 💳",callback_data=go_out_money_callback))
    # keyboard.add(InlineKeyboardButton(text="Депозит средств 💵",callback_data=deposit_money_callback))\
    buttons = [
        [InlineKeyboardButton(text="Вывод средств 💳",callback_data=withdrawal_money_callback)],
        [InlineKeyboardButton(text="Депозит средств 💵",callback_data=deposit_money_callback)]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard

def submit_deposit_balance_keyboard():
    buttons = [
        [InlineKeyboardButton(text = "Подтвердить ✅",callback_data=success_submit_deposit_callback)],
        [InlineKeyboardButton(text = "Отмена ❌",callback_data=cancel_callback)],
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard

def submit_withdrawal_balance_keyboard():
    buttons = [
        [InlineKeyboardButton(text = "Подтвердить ✅",callback_data=success_submit_withdrawal_callback)],
        [InlineKeyboardButton(text = "Отмена ❌",callback_data=cancel_callback)],
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard




