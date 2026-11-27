data = {
    "yahoo": {
        "url": "https://finance.yahoo.com/quote/",
        "headers": {
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Sec-Fetch-Site": "same-origin",
            "Sec-Fetch-Dest": "document",
            "Accept-Language": "en",
            "Sec-Fetch-Mode": "navigate",
            "Host": "finance.yahoo.com",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1.2 Safari/605.1.15",
            "Referer": "https://finance.yahoo.com/",
            "Connection": "keep-alive",
        },
        "cookies": {
            "maex": "%7B%22v2%22%3A%7B%7D%7D",
            "PRF": "t%3DNSRGY%252BAAPL%252BRR.L%252BLINK-USD%252BSOFI%252BLI%252BSONY%252B%255EGSPC%252BMETA%252BAMZN%252B%255EDJI%252B%255EIXIC%252BT%252BYNDX%252BNVDA%26newChartbetateaser%3D1",
            "axids": "gam=y-vbv_EkBE2uJQKH8cTbdTkO9_IaZwjYai~A&dv360=eS1rYm9fZnRsRTJ1RzJacWxUUERyVmpuc0VQZk9xZXBaNH5B",
            "gam_id": "y-vbv_EkBE2uJQKH8cTbdTkO9_IaZwjYai~A",
            "tbla_id": "792345c3-2557-4c16-95ba-73e6267d8cf7-tuctc48b2c3",
            "cmp": "t=1701700260&j=0&u=1---",
            "gpp": "DBAA",
            "gpp_sid": "-1",
            "A1": "d=AQABBDctT2UCEOrgoEdyI6GqsbwHgdv8hBkFEgEBCAEUW2WHZZ6ob2UB_eMBAAcINy1PZdv8hBk&S=AQAAAq0baU3Qm908OA4R_9D6Ejw",
            "A1S": "d=AQABBDctT2UCEOrgoEdyI6GqsbwHgdv8hBkFEgEBCAEUW2WHZZ6ob2UB_eMBAAcINy1PZdv8hBk&S=AQAAAq0baU3Qm908OA4R_9D6Ejw",
            "A3": "d=AQABBDctT2UCEOrgoEdyI6GqsbwHgdv8hBkFEgEBCAEUW2WHZZ6ob2UB_eMBAAcINy1PZdv8hBk&S=AQAAAq0baU3Qm908OA4R_9D6Ejw",
            "GUC": "AQEBCAFlWxRlh0IegQSf&s=AQAAAF39Kt0V&g=ZVnMKQ",
        }
    },
}

texts = {
    "RU": {
        "start": {
            "start_message": "👋Добро пожаловать!\nЯ ваш персональный бот MarketMate.\nЯ помогаю следить вам за актуальными ценами акций.",
            "keyboard_buttons": [
                "Цена",
                "Добавить отслеживание",
                "Удалить отслеживание",
                "Активные тикеры",
                "✨Поддержать авторов✨",
                "Связь с нами⁉️"
            ]
        },
        "price": {
            "instruction": "Введите тикер организации.\n\nК примеру:\n▷ Apple - AAPL\n▷ TESLA - TSLA",
            "ok_result_message": lambda name, price, percent: f"Цена на {name[:-1]} данный момент {price}＄ {percent if percent < 0 else "+" + str(percent)}%",
            "error_not_supported_ticker": "Такого тикера не существует или он временно не поддерживается."
        },
        "add": {
            "first_instruction": "Введите тикер организации.\n\nК примеру:\n▷Apple - AAPL\n▷TESLA - TSLA",
            "second_instruction": "Отлично, теперь введите раз в сколько часов будет рассылка, но не более 24, иначе рассылки не будет.",
            "added_message": lambda name, period: f"Теперь цена на {name[:-1]} будет присылаться {"каждый" if period == 1 else "каждые"} {str(period) + " час" if period % 10 == 1 and period != 11 else (str(period) + " часа" if period % 10 < 5 and not (20 >= period >= 5) else str(period) + " часов")}.",
            "period_negative": "Частота рассылки не может быть отрицательной.",
            "period_must_be_integer": "Частота должна быть целым числом.",
            "error_not_supported_ticker": "Такого тикера не существует или он временно не поддерживается."
        },
        "check_tickers": {
            "start_of_message": "На данный момент отслеживаются:\n",
            "continue_of_message": lambda name, period: f"▷ {name[:-1]} с частотой рассылки раз в {str(period) + " час" if period % 10 == 1 and period != 11 else (str(period) + " часа" if period % 10 < 5 and not (20 >= period >= 5) else str(period) + " часов")}\n",
            "error_not_existed_tickers": "Ни один тикер не отслеживается."
        },
        "delete": {
            "instruction": "Введите отслеживаемый тикер организации.",
            "deleted_message": lambda name: f"{name[:-1]} больше не отслеживается.",
            "error_not_existed_ticker": "Такой тикер не отслеживается."
        },
        "scheduled_message": {
            "start_of_message": "Цены на отслеживаемые тикеры:\n",
            "continue_of_message_good_present": lambda name, price, percent: f"▷ {name[:-1]} цена на данный момент равна {price}＄ 🔥{percent if percent < 0 else "+" + str(percent)}%\n",
            "continue_of_message": lambda name, price, percent: f"▷ {name[:-1]} цена на данный момент равна {price}＄ {percent if percent < 0 else "+" + str(percent)}%\n",
        },
        "donate": {
            "donate_button": "Поддержать",
            "donate_message": "В боте нет рекламы и платных функций.\n\nЕсли Вам нравится функционал бота и Вы хотите поддержать проект, то Вы можете отправить пожертвование."
        },
        "feedback_message": "По всем вопросам и предложениям пишите:\n\n@MarketMateSupport",
        "cancel_command_button": "Отменить❌",
        "cancel_message": "✅Действие отменено",
        "not_existed_command": "Неизвестное сообщение! Нажмите /start"
    }
}
