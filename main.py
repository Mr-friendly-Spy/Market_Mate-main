"""INITIALIZE TELEGRAM BOT"""
import os

from dotenv import load_dotenv
from telebot.async_telebot import AsyncTeleBot
from telebot import asyncio_filters
from telebot.asyncio_storage import StateMemoryStorage

from tool import data_base

# ============================================= INIT ============================================= #
load_dotenv()
API = str(os.environ.get("TELEGRAM_API"))

bot = AsyncTeleBot(API, state_storage=StateMemoryStorage())
bot.add_custom_filter(asyncio_filters.StateFilter(bot))

db = data_base.Database("MarketMate_bot.db")
