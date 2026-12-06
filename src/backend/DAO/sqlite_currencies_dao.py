import sqlite3 as sql
from .currencies_dao import CurrenciesDAO
from ..exceptions import BDUnavailable


class SQLiteCurrenciesDAO(CurrenciesDAO):
    def __init__(self, bd_config):
        self.bd_file_path = bd_config["file_path"]

    try:
        def get_all(self):
            with sql.connect(self.bd_file_path) as bd:
                cursor = bd.cursor()
                cursor.execute("SELECT * FROM Currencies")
                result = cursor.fetchall()
                print(result)
                cursor.close()
                return result

        def get_by_code(self, code):
             with sql.connect(self.bd_file_path) as bd:
                cursor = bd.cursor()
                cursor = cursor.execute("SELECT * FROM Currencies WHERE Currencies.CODE = ?",
                               (code,))
                result = cursor.fetchall()
                cursor.close()
                return result

        def add_currency(self, code, name, sign):
            with sql.connect(self.bd_file_path) as bd:
                cursor = bd.cursor()
                cursor.execute("INSERT INTO Currencies (Code, FullName, Sign) " "VALUES (?, ?, ?)",
                               (code, name, sign))
                bd.commit()
                result = cursor.execute("SELECT * FROM Currencies WHERE Currencies.CODE = ?",
                                        (code,)).fetchall()
                cursor.close()
                return result

    except sql.DatabaseError:
        raise BDUnavailable
