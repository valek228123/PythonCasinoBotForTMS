from aiogram.fsm.state import State, StatesGroup


class DepositBalanceStates(StatesGroup):
    deposit = State()
    submit = State()

class WithdrawalBalanceStates(StatesGroup):
    withdrawal = State()
    submit = State()