from .exchange_rates import ExchangeRatesDAO
import sqlite3 as sql

class SqliteExchangeRatesDao(ExchangeRatesDAO):
    def __init__(self, bd_config):
        self.bd_file_path = bd_config["file_path"]

    def get_all_exchange_rates(self):
        with sql.connect(self.bd_file_path) as bd:
            cursor = bd.cursor()
            cursor.execute("SELECT ExchangeRates.ID, ExchangeRates.Rate, Currencies.* FROM ExchangeRates INNER JOIN Currencies "
                           "ON ExchangeRates.BaseCurrencyId = Currencies.ID "
                           "OR ExchangeRates.TargetCurrencyId = Currencies.ID")
            result = cursor.fetchall()
            cursor.close()
            return result

    def get_exchange_rates_by_code(self, base_сurrency_code, target_currency_code):
        with sql.connect(self.bd_file_path) as bd:
            cursor = bd.cursor()
            cursor.execute(
                """SELECT ExchangeRates.ID, ExchangeRates.Rate, Currencies.* FROM ExchangeRates INNER JOIN Currencies 
                        ON (ExchangeRates.BaseCurrencyId = ? AND ExchangeRates.TargetCurrencyId = ?)
                        AND (Currencies.ID = ? or Currencies.ID = ?)""", (base_сurrency_code, target_currency_code))
            result = cursor.fetchall()
            print(result)
            cursor.close()
            return result

    def add_exchange_rates(self, code_name, name, sign):
        pass
