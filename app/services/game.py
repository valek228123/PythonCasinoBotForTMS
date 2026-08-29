from ..callbacks.game import (
    basket_callback,
    bowling_callback,
    darts_callback,
    dice_callback,
    football_callback,
    slot_machine_callback,
)
from ..constants import EMOJI_MAP_MODEL
from ..db.connector import async_session
from ..models import GamesModel
from ..services.users import get_user_by_id
from ..texts.game import LOSE_GAME_TEXT, STAY_GAME_TEXT, WIN_GAME_TEXT
from .balance import add_money_balance, take_money_balance


async def slots_game(emoji_callback: str, user_id: int, bet_amount: int, dice_value: int) -> str:
    user = await get_user_by_id(user_id)
    balance_now = user.balance
    balance_new = balance_now
    if emoji_callback == darts_callback:
        if dice_value in [4, 5]:
            balance_new += bet_amount
        elif dice_value == 6:
            balance_new += bet_amount * 2
            bet_amount *= 2
        else:
            balance_new -= bet_amount
    if emoji_callback == football_callback:
        if dice_value in [3, 4, 5]:
            balance_new += bet_amount
        else:
            balance_new -= bet_amount
    if emoji_callback == dice_callback:
        if dice_value in [5, 6]:
            balance_new += bet_amount
        elif dice_value in [3, 4]:
            pass
        else:
            balance_new -= bet_amount
    if emoji_callback == basket_callback:
        if dice_value in [4, 5]:
            balance_new += bet_amount
        else:
            balance_new -= bet_amount
    if emoji_callback == bowling_callback:
        if dice_value == 10:
            balance_new += bet_amount * 2
            bet_amount *= 2
        elif dice_value in [4, 5, 6, 7, 8, 9]:
            balance_new += bet_amount
        else:
            balance_new -= bet_amount
    if emoji_callback == slot_machine_callback:
        if dice_value == 64:
            balance_new += bet_amount * 2
            bet_amount *= 2
        if dice_value in [1, 22, 43]:
            balance_new += bet_amount
        else:
            balance_new -= bet_amount

    if balance_new > balance_now:
        text = WIN_GAME_TEXT.format(winning=bet_amount, balance=balance_new)
        await add_money_balance(user, bet_amount)
    elif balance_new < balance_now:
        text = LOSE_GAME_TEXT.format(balance=balance_new)
        await take_money_balance(user, bet_amount)
    else:
        text = STAY_GAME_TEXT.format(balance=balance_new)

    if balance_new - balance_now == bet_amount:
        ratio = 2
    elif balance_new - balance_now == bet_amount * 2:
        ratio = 3
    elif balance_new - balance_now == 0:
        ratio = 1
    else:
        ratio = 0

    game = GamesModel(user_is=user.id,
                      bet_amount=bet_amount,
                      ratio=ratio,
                      type_slot=EMOJI_MAP_MODEL.get(emoji_callback),
                      winning = balance_new-balance_now)
    async with async_session() as session:
        session.add(game)
        await session.commit()
        await session.refresh(game)

    return text
