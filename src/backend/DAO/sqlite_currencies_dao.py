import sqlite3 as sql
from .currencies_dao import CurrenciesDAO
from ..exceptions import BDUnavailable

class SQLiteCurrenciesDAO(CurrenciesDAO):
    def __init__(self):
        self.bd_connect = sql.connect("test.db")

    def get_all(self):
        try:
            cursor = self.bd_connect.cursor()
            cursor.execute("""SELECT * FROM Currencies""")
            return cursor.fetchall()
        except sql.DatabaseError:
            raise BDUnavailable

    def get_currency_by_name(self):
        pass

    def add_currency(self):
        pass
