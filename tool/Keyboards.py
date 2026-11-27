from telebot.types import ReplyKeyboardMarkup, KeyboardButton

from Data import texts


# ============================================= KEYBOARDS ============================================================ #
def menu_keyboard() -> ReplyKeyboardMarkup:
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    list_of_buttons = texts["RU"]["start"]["keyboard_buttons"]
    markup.row(list_of_buttons[0], list_of_buttons[3])
    markup.row(list_of_buttons[1], list_of_buttons[2])
    markup.row(list_of_buttons[4], list_of_buttons[5])
    return markup


def cancel_keyboard() -> ReplyKeyboardMarkup:
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(KeyboardButton(texts["RU"]["cancel_command_button"]))
    return markup
