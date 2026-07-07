from aiogram.utils.keyboard import InlineKeyboardButton, InlineKeyboardMarkup
from ..callbacks.general import balans_callback
from ..callbacks.game import darts_callback,football_callback,bowling_callback,basket_callback,dice_callback,slot_machine_callback

def game_keyboard():
    buttons = [
        [
            InlineKeyboardButton(text="🎲 Бросить кубик", callback_data=dice_callback),
            InlineKeyboardButton(text="🏀 Бросить мяч", callback_data=basket_callback),
        ],
        [
            InlineKeyboardButton(text="🎯 Метнуть дартс", callback_data=darts_callback),
            InlineKeyboardButton(text="🎰 Крутить слоты", callback_data=slot_machine_callback),
        ],
        [
            InlineKeyboardButton(text="⚽️ Ударить мяч", callback_data=football_callback),
            InlineKeyboardButton(text="🎳 Сбить кегли", callback_data=bowling_callback),
        ],
        [
            InlineKeyboardButton(text="💰 Изменения баланса", callback_data=balans_callback)
        ]
    ]


    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard