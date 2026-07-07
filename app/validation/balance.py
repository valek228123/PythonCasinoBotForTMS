from aiogram import Bot
from ..texts.balance import RANGE_ERROR_DEPOSIT_TEXT, VALUE_ERROR_DEPOSIT_TEXT, RANGE_ERROR_WITHDRAW_TEXT, \
    VALUE_ERROR_WITHDRAW_TEXT


def validate_deposit(msg_text: str) -> tuple[bool, str, int | None]:
    text = ""
    try:
        deposit = int(msg_text)
        if deposit < 0 or deposit > 999:
            text = RANGE_ERROR_DEPOSIT_TEXT
            return False, text, None
    except ValueError:
        text = VALUE_ERROR_DEPOSIT_TEXT
        return False, text, None
    return True, text, deposit


def validate_withdrawal(msg_text: str, balance: float) -> tuple[bool, str, int | None]:
    text = ""
    try:
        withdrawal = int(msg_text)
        if balance < withdrawal:
            text = RANGE_ERROR_WITHDRAW_TEXT.format(balance=balance)
            return False, text, None
    except ValueError as ex:
        text = VALUE_ERROR_WITHDRAW_TEXT
        return False, text, None
    return True, text, withdrawal
