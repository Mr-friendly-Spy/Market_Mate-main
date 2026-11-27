from requests import get, HTTPError
from bs4 import BeautifulSoup
import yfinance as yf

from Data import data


# ============================================ PARSER TOOLS ========================================================== #
def get_yahoo(ticker: str) -> BeautifulSoup | None:
    """
    Use this method to get page of Yahoo Financials.
    :param ticker: Ticker of company.
    :type ticker: str
    :return: BeautifulSoup page or None
    """
    try:
        params = {
            "p": ticker
        }
        page = get(data["yahoo"]["url"] + ticker,
                   params=params,
                   cookies=data["yahoo"]["cookies"],
                   headers=data["yahoo"]["headers"])
        soup = BeautifulSoup(page.text, "html.parser")
        return soup
    except Exception as ex:
        print(ex)
        return None


# ============================================== GET PRICE =========================================================== #
def get_price(ticker: str) -> float | None:
    """
    Use this method to get price of stock.
    :param ticker: Ticker of company.
    :return: Price or None
    """
    try:
        ticker_ = yf.Ticker(ticker)
        price_now: float = ticker_.get_info()["currentPrice"]
        return price_now
    except HTTPError:
        return None


# ========================================== GET CHANGE PERCENT ====================================================== #
def get_change_percent(ticker: str) -> float | None:
    """
    Use this method to get price change percent of stock.
    :param ticker: Ticker of company.
    :return: Percent or None
    """
    try:
        ticker_ = yf.Ticker(ticker)
        res = ticker_.get_info()
        price_now: float = res["currentPrice"]
        price_prev_close: float = res["previousClose"]
        return round(((price_now - price_prev_close) / price_prev_close) * 100, 2)
    except HTTPError:
        return None


# ============================================= GET LONG NAME ======================================================== #
def get_long_name(ticker: str) -> str | None:
    """
    Use this method to get long name of company.
    :param ticker: Ticker of company.
    :return: Name or None
    """
    try:
        ticker_ = yf.Ticker(ticker)
        res = ticker_.get_info()
        return res["longName"]
    except HTTPError:
        return None


# ============================================= IS MARKET OPEN ======================================================= #
def is_market_open(ticker: str) -> bool | None:
    """
    Use this method to check if market of stock open.
    :param ticker: Ticker of company.
    :return: Status of market or None
    """
    try:
        soup = get_yahoo(ticker)
        if "open" in soup.find_all("div", id="quote-market-notice")[0].string:
            return True
        else:
            return False
    except IndexError:
        return None
