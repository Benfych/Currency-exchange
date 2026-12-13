from ..utils import Registry
from ..exceptions import ExchangeRateNotFound, ExchangeRateAlreadyExists


class ExchangeRatesModel:
    def __init__(self):
        self._exchange_rates_dao = Registry.get_dao("SQLiteExchangeRatesDao")
        self._currencies_model = Registry.get_model("CurrenciesModel")

    def get_all_exchange_rates(self):
        return self._exchange_rates_dao.get_all_exchange_rates()

    def get_exchange_rate_by_code(self, base_cur_code, target_cur_code):
        base_cur_index = self._currencies_model.get_currency_by_code(base_cur_code)[0][0]
        target_cur_index = self._currencies_model.get_currency_by_code(target_cur_code)[0][0]
        result = self._exchange_rates_dao.get_exchange_rates_by_code(base_cur_index, target_cur_index)
        if len(result) == 0:
            raise ExchangeRateNotFound
        return result

    def add_exchange_rate(self, base_cur_code, target_cur_code, rate):
        base_cur_index = self._currencies_model.get_currency_by_code(base_cur_code)[0][0]
        target_cur_index = self._currencies_model.get_currency_by_code(target_cur_code)[0][0]
        unique_exchange_rate = self._exchange_rates_dao.get_exchange_rates_by_code(base_cur_index, target_cur_index)
        if len(unique_exchange_rate) != 0:
            raise ExchangeRateAlreadyExists
        result = self._exchange_rates_dao.add_exchange_rates(base_cur_index, target_cur_index, rate)
        if result:
            return self._exchange_rates_dao.get_exchange_rates_by_code(base_cur_index, target_cur_index)
        return None

    def change_exchange_rate(self, base_cur_code, target_cur_code, rate):
        exchange_rate_index = self.get_exchange_rate_by_code(base_cur_code, target_cur_code)[0][0]
        result = self._exchange_rates_dao.change_exchange_rates(exchange_rate_index, rate)
        if result:
            return self.get_exchange_rate_by_code(base_cur_code, target_cur_code)
        return None

