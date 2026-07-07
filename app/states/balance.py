from aiogram.fsm.state import  StatesGroup, State

class DepositBalanceStates(StatesGroup):
    deposit = State()
    submit = State()

class WithdrawalBalanceStates(StatesGroup):
    withdrawal = State()
    submit = State()