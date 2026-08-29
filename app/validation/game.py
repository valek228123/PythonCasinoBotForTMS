from ..texts.game import RANGE_ERROR_BET_TEXT, VALUE_ERROR_BET_TEXT


def validate_slot(msg_text: str, balance: float) -> tuple[bool, str, int | None]:
    text = ""
    try:
        bet_amount: int = int(msg_text)
        if not 0 < bet_amount <= balance:
            text = RANGE_ERROR_BET_TEXT.format(balance = balance)
            return False, text, None
    except ValueError:
        text = VALUE_ERROR_BET_TEXT.format(balance=balance)
        return False, text, None
    return True, text, bet_amount


