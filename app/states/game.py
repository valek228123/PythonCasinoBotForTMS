from aiogram.fsm.state import State, StatesGroup


class GameStates(StatesGroup):
    write_amount = State()