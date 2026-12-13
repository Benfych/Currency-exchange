from .exchange_rates import ExchangeRatesDAO
from ..exceptions import BDUnavailable
import sqlite3 as sql

class SQLiteExchangeRatesDao(ExchangeRatesDAO):
    def __init__(self, bd_config):
        self.bd_file_path = bd_config["file_path"]

    try:
        def get_all_exchange_rates(self):
            with sql.connect(self.bd_file_path) as bd:
                cursor = bd.cursor()
                cursor.execute("SELECT ExchangeRates.ID, ExchangeRates.Rate, Currencies.*, ExchangeRates.BaseCurrencyId,"
                               "ExchangeRates.TargetCurrencyId FROM Currencies "
                               "INNER JOIN ExchangeRates ON ExchangeRates.BaseCurrencyId = Currencies.ID "
                               "OR ExchangeRates.TargetCurrencyId = Currencies.ID")

                result = cursor.fetchall()
                cursor.close()
                return result

        def get_exchange_rates_by_code(self, base_сurrency_code, target_currency_code):
            with sql.connect(self.bd_file_path) as bd:
                cursor = bd.cursor()
                cursor.execute(
                    """SELECT ExchangeRates.ID, ExchangeRates.Rate, Currencies.*, 
                            ExchangeRates.BaseCurrencyId, ExchangeRates.TargetCurrencyId
                            FROM ExchangeRates INNER JOIN Currencies 
                            ON (ExchangeRates.BaseCurrencyId = ? AND ExchangeRates.TargetCurrencyId = ?)
                            AND (Currencies.ID = ? or Currencies.ID = ?)""", (base_сurrency_code, target_currency_code)*2)
                result = cursor.fetchall()
                cursor.close()
                return result

        def add_exchange_rates(self, base_сurrency_code, target_currency_code, rate):
            with sql.connect(self.bd_file_path) as bd:
                cursor = bd.cursor()
                cursor.execute(
                    """INSERT INTO ExchangeRates  (BaseCurrencyId, TargetCurrencyId, Rate) 
                       VALUES (?, ?, ?)""", (base_сurrency_code, target_currency_code, rate))
                cursor.close()
                return True

        def change_exchange_rates(self, exchange_rate_index, rate):
            with sql.connect(self.bd_file_path) as bd:
                cursor = bd.cursor()
                cursor.execute(
                    """UPDATE ExchangeRates SET Rate = ? WHERE ID = ?""",
                    (rate, exchange_rate_index))
                cursor.close()
                return True

    except sql.DatabaseError:
        raise BDUnavailable