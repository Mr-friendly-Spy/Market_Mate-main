from telebot.asyncio_handler_backends import State, StatesGroup


# ========================================= STATES FOR SOME STEPS ==================================================== #
class PriceState(StatesGroup):
    ticker = State()


class AddState(StatesGroup):
    ticker = State()
    period = State()


class DeleteState(StatesGroup):
    ticker = State()
