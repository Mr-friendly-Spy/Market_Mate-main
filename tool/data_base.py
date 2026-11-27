"""Database class for working with SQLite database."""
import sqlite3
from datetime import datetime


# =========================================== DATABASE =========================================== #
class Database:
    """Class for working with the database"""

    def __init__(self, path: str):
        """Initialize the database"""
        self.conn = sqlite3.connect(path)
        self.cursor = self.conn.cursor()

    def user_exists(self, chat_id: int | str) -> bool:
        """Check if user exists in the database"""
        result = self.cursor.execute(
            "SELECT id FROM users WHERE chat_id = ?",
            (chat_id,))
        return bool(len(result.fetchall()))

    def get_user_id(self, chat_id: int | str) -> int | str | None:
        """Get user id from the database"""
        result = self.cursor.execute(
            "SELECT id FROM users WHERE chat_id = ?",
            (chat_id,))
        return result.fetchone()[0]

    def add_user(self, chat_id: int | str) -> None:
        """Add user to the database"""
        self.cursor.execute(
            "INSERT INTO users (chat_id) VALUES (?)",
            (chat_id,))
        return self.conn.commit()

    def ticker_on_id_exists(self,
                            chat_id: int | str,
                            ticker: str) -> bool:
        """Check if ticker exists in the database"""
        result = self.cursor.execute(
            "SELECT id FROM current_tickers WHERE user_id = ? AND ticker = ?",
            (self.get_user_id(chat_id), ticker))
        return bool(len(result.fetchall()))

    def add_ticker(self,
                   chat_id: int | str,
                   ticker: str,
                   period: int) -> None | int:
        """Add ticker to the database"""
        if not self.ticker_on_id_exists(chat_id, ticker):
            self.cursor.execute(
                "INSERT INTO current_tickers (user_id, ticker, period, last_displayed) VALUES (?, ?, ?, ?)",
                (self.get_user_id(chat_id), ticker, period, datetime.now().hour))
            return self.conn.commit()
        return 208

    def get_tickers(self, chat_id: int | str) -> list:
        """Get all tickers from the database"""
        result = self.cursor.execute(
            "SELECT id, ticker, period, last_displayed FROM current_tickers WHERE user_id = ? ORDER by id",
            (self.get_user_id(chat_id),))
        return result.fetchall()

    def del_ticker(self,
                   chat_id: int | str,
                   ticker: str) -> None:
        """Delete ticker from the database"""
        self.cursor.execute(
            "DELETE FROM current_tickers WHERE user_id = ? AND ticker = ?",
            (self.get_user_id(chat_id), ticker))
        return self.conn.commit()

    def get_len_base(self) -> int:
        """Get the number of users in the database"""
        result = self.cursor.execute("SELECT * FROM users")
        return len(result.fetchall())

    def get_user_chat_id(self, user_id: int | str) -> int | None:
        """Get user chat id from the database"""
        result = self.cursor.execute(
            "SELECT chat_id FROM users WHERE id = ?",
            (user_id,))
        return result.fetchone()[0]

    def add_last_disp(self,
                      time: str,
                      ticker_id: int | str) -> None:
        """Update last displayed time for ticker"""
        self.cursor.execute(
            "UPDATE current_tickers SET last_displayed = ? WHERE id = ?",
            (time, ticker_id))
        return self.conn.commit()

    def close(self) -> None:
        """Close the database connection"""
        self.conn.close()
