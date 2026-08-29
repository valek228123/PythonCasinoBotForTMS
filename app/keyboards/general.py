from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton

from ..callbacks.general import balans_callback, cancel_callback, play_games_callback


def create_start_keyboard():
    keyboard = InlineKeyboardBuilder()
    keyboard.add(InlineKeyboardButton(text="Изменения баланса 💸", callback_data=balans_callback))
    keyboard.add(InlineKeyboardButton(text="Играть в игры 🎰", callback_data=play_games_callback))
    return keyboard.as_markup()


def cancel_keyboard():
    keyboard = InlineKeyboardBuilder()
    keyboard.add(InlineKeyboardButton(text = "Отмена ❌",callback_data=cancel_callback))
    return keyboard.as_markup()