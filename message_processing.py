"""Processing user commands and sending messages to the user."""
import asyncio

from telebot.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

from Coroutines import send_scheduled_message
from tool.Keyboards import menu_keyboard, cancel_keyboard
from tool.Request import get_price, get_change_percent, get_long_name
from tool.States import PriceState, AddState, DeleteState
from Data import texts
from main import bot, db

bot.m()
# ====================================== CANCEL ================================================== #
@bot.message_handler(state="*",
                     func=lambda message: message.text.find(texts["RU"]["cancel_command_button"]) == 0)
async def cancel(message: Message):
    await bot.send_message(
        message.chat.id,
        texts["RU"]["cancel_message"],
        reply_markup=menu_keyboard())
    await bot.delete_state(message.from_user.id, message.chat.id)


# ======================================= START ================================================== #
@bot.message_handler(commands=["start"])
async def start(message: Message):
    if not db.user_exists(message.chat.id):
        db.add_user(message.chat.id)
    await bot.send_message(
        message.chat.id,
        texts["RU"]["start"]["start_message"],
        reply_markup=menu_keyboard())


# ======================================= PRICE ================================================== #
@bot.message_handler(
    func=lambda message: True and message.text.find(texts["RU"]["start"]["keyboard_buttons"][0]) == 0
)
async def price_start(message: Message):
    await bot.set_state(message.from_user.id, PriceState.ticker, message.chat.id)
    await bot.send_message(
        message.chat.id,
        texts["RU"]["price"]["instruction"],
        reply_markup=cancel_keyboard())


@bot.message_handler(state=PriceState.ticker)
async def price_res(message: Message):
    res = get_price(message.text)
    text: dict = texts["RU"]["price"]
    if res:
        await bot.send_message(
            message.chat.id,
            text["ok_result_message"](get_long_name(message.text.upper()),
                                      res, get_change_percent(message.text)),
            reply_markup=menu_keyboard())
        await bot.delete_state(message.from_user.id, message.chat.id)
    else:
        await bot.send_message(message.chat.id, text["error_not_supported_ticker"])


# ======================================== ADD =================================================== #
@bot.message_handler(
    func=lambda message: True and message.text.find(texts["RU"]["start"]["keyboard_buttons"][1]) == 0
)
async def start_add(message: Message):
    await bot.set_state(message.from_user.id, AddState.ticker, message.chat.id)
    await bot.send_message(
        message.chat.id,
        texts["RU"]["add"]["first_instruction"],
        reply_markup=cancel_keyboard())


@bot.message_handler(state=AddState.ticker)
async def get_ticker(message: Message):
    if get_price(message.text):
        await bot.send_message(message.chat.id, texts["RU"]["add"]["second_instruction"])
        await bot.set_state(message.from_user.id, AddState.period, message.chat.id)
        async with bot.retrieve_data(message.from_user.id, message.chat.id) as temp_data:
            temp_data["ticker"] = message.text.upper()
    else:
        await bot.send_message(message.chat.id, texts["RU"]["add"]["error_not_supported_ticker"])


@bot.message_handler(state=AddState.period)
async def add_res(message: Message):
    try:
        if int(message.text) > 0:
            async with bot.retrieve_data(message.from_user.id, message.chat.id) as temp_data:
                db.add_ticker(message.chat.id, temp_data["ticker"], int(message.text))
                await bot.send_message(
                    message.chat.id,
                    texts["RU"]["add"]["added_message"](get_long_name(temp_data["ticker"]),
                                                        int(message.text)),
                    reply_markup=menu_keyboard())
            await bot.delete_state(message.from_user.id, message.chat.id)
        else:
            await bot.send_message(message.chat.id, texts["RU"]["add"]["period_negative"])
    except ValueError:
        await bot.send_message(message.chat.id, texts["RU"]["add"]["period_must_be_integer"])


# ================================= CHECK TICKERS ================================================ #
@bot.message_handler(func=lambda message: True and message.text.find(texts["RU"]["start"]["keyboard_buttons"][3]) == 0)
async def check_tickers(message: Message):
    tickers = db.get_tickers(message.chat.id)
    text: dict = texts["RU"]["check_tickers"]
    if len(tickers) != 0:
        response_message: str = text["start_of_message"]
        for ticker in tickers:
            response_message += text["continue_of_message"](get_long_name(ticker[1]), ticker[2])
        await bot.send_message(message.chat.id, response_message)
    else:
        await bot.send_message(message.chat.id, text["error_not_existed_tickers"])


# ===================================== DELETE =================================================== #
@bot.message_handler(
    func=lambda message: True and message.text.find(texts["RU"]["start"]["keyboard_buttons"][2]) == 0
)
async def delete_start(message: Message):
    await bot.set_state(message.from_user.id, DeleteState.ticker, message.chat.id)
    await bot.send_message(
        message.chat.id,
        texts["RU"]["delete"]["instruction"],
        reply_markup=cancel_keyboard())


@bot.message_handler(state=DeleteState.ticker)
async def delete_res(message: Message):
    text: dict = texts["RU"]["delete"]
    if db.ticker_on_id_exists(message.chat.id, message.text.upper()):
        db.del_ticker(message.chat.id, message.text.upper())
        await bot.send_message(
            message.chat.id,
            text["deleted_message"](get_long_name(message.text.upper())),
            reply_markup=menu_keyboard())
    else:
        await bot.send_message(message.chat.id, text["error_not_existed_ticker"])


# ==================================== FEEDBACK ================================================== #
@bot.message_handler(func=lambda message: True and message.text.find(texts["RU"]["start"]["keyboard_buttons"][5]) == 0)
async def feedback(message: Message):
    await bot.send_message(message.chat.id, texts["RU"]["feedback_message"])


# ===================================== DONATE =================================================== #
@bot.message_handler(func=lambda message: True and message.text.find(texts["RU"]["start"]["keyboard_buttons"][4]) == 0)
async def donate(message: Message):
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton(texts["RU"]["donate"]["donate_button"],
                             url="https://pay.cloudtips.ru/p/45491970"))
    await bot.send_message(message.chat.id, texts["RU"]["donate"]["donate_message"],
                           reply_markup=markup)


# =============================== NOT EXISTED COMMAND ============================================ #
@bot.message_handler(func=lambda message: True)
async def not_existed_command(message: Message):
    await bot.reply_to(message, texts["RU"]["not_existed_command"])


# ===================================== OTHER ==================================================== #
async def main():
    await asyncio.gather(bot.infinity_polling(), send_scheduled_message())


if __name__ == '__main__':
    asyncio.run(main())
