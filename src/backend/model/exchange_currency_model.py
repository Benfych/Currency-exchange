from ..utils.registry import Registry

class ExchangeCurrencyModel:
    def __init__(self):
        self._currencies_dao = Registry.get_dao("SQLiteCurrenciesDAO")
        self._exchange_rates_dao = Registry.get_dao("SQLiteExchangeRatesDao")

    def get_exchange_currency(self, base_cur_code, target_cur_code, amount):
        base_cur_index = self._currencies_dao.get_by_code(base_cur_code)[0][0]
        target_cur_index = self._currencies_dao.get_by_code(target_cur_code)[0][0]
        AB = (self._exchange_rates_dao.get_exchange_rates_by_code(base_cur_index, target_cur_index))
        if len(AB) != 0:
            rate = AB[0][1]
            converted_amount = round(float(amount) * rate, 2)
            AB.append((rate, amount, converted_amount))
            return AB

        BA = (self._exchange_rates_dao.get_exchange_rates_by_code(target_cur_index, base_cur_index))
        if len(BA) != 0:
            rate = BA[0][1]
            converted_amount = round(float(amount) / rate, 2)
            BA.append([rate, amount, converted_amount])
            return BA






