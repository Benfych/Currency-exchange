import sqlite3 as sql
from .currencies_dao import CurrenciesDAO


class SQLiteCurrenciesDAO(CurrenciesDAO):
    def __init__(self):
        self.bd_connect = sql.connect("test.db")

    def get_all(self):
        cursor = self.bd_connect.cursor()
        cursor.execute("""SELECT * FROM Currencies""")
        return cursor.fetchall()
        cursor.close()

    def get_currency_by_name(self):
        pass

    def add_currency(self):
        pass

