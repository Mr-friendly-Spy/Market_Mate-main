from main import bot, db
from datetime import datetime
from tool.Request import get_price, get_change_percent, get_long_name, is_market_open
from Data import texts
import asyncio


# ========================================= SCHEDULED MESSAGE ======================================================== #
async def send_scheduled_message() -> None:
    while True:
        if datetime.now().minute == 0:
            for user_id in range(1, db.get_len_base() + 1):
                text: dict = texts["RU"]["scheduled_message"]
                chat_id: int = db.get_user_chat_id(user_id)
                tickers = db.get_tickers(chat_id)
                response_text: str = text["start_of_message"]
                send = False
                for ticker in tickers:
                    time_of_send: int = ticker[3] + ticker[2]
                    if ((time_of_send if time_of_send < 24 else time_of_send - 24) <= datetime.now().hour
                            and is_market_open(ticker[1])):
                        send = True
                        res: float = get_price(ticker[1])
                        percent: float = get_change_percent(ticker[1])
                        if abs(percent) >= 5:
                            response_text += text["continue_of_message_good_present"](get_long_name(ticker[1]),
                                                                                      res, percent)
                        else:
                            response_text += text["continue_of_message"](get_long_name(ticker[1]), res, percent)
                        db.add_last_disp(datetime.now().hour, ticker[0])
                if send:
                    await bot.send_message(chat_id, response_text)
        await asyncio.sleep(60)
