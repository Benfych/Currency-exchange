from .model import Model
from ..utils import Registry
from ..exceptions import ExchangeRateNotFound, ExchangeRateAlreadyExists


class ExchangeRatesModel(Model):
    def __init__(self, bd):
        super().__init__(bd)
        self._currencies_model = Registry.get_model("CurrenciesModel")

    def get_all_exchange_rates(self):
        return self._dao.get_all_exchange_rates()

    def get_exchange_rates_by_code(self, base_cur_code, target_cur_code):
        base_cur_code = self._currencies_model.get_currency_by_code(base_cur_code)[0][0]
        target_cur_code = self._currencies_model.get_currency_by_code(target_cur_code)[0][0]
        result = self._dao.get_exchange_rates_by_code(base_cur_code, target_cur_code)
        if len(result) == 0:
            raise ExchangeRateNotFound
        return result

    def add_exchange_rate(self, base_cur_code, target_cur_code, rate):
        unique_exchange_rate = self._dao.get_exchange_rates_by_code(base_cur_code, target_cur_code)
        if len(unique_exchange_rate) != 0:
            raise ExchangeRateAlreadyExists
        base_cur_index = self._currencies_model.get_currency_by_code(base_cur_code)[0][0]
        target_cur_index = self._currencies_model.get_currency_by_code(target_cur_code)[0][0]
        result = self._dao.add_exchange_rates(base_cur_index, target_cur_index, rate)
        if result:
            return self._dao.get_exchange_rates_by_code(base_cur_index, target_cur_index)
        return None

    def change_exchange_rate(self, base_cur_code, target_cur_code, rate):
        # base_cur_index = self._currencies_model.get_currency_by_code(base_cur_code)[0][0]
        # target_cur_index = self._currencies_model.get_currency_by_code(target_cur_code)[0][0]
        exchange_rate_index = self.get_exchange_rates_by_code(base_cur_code, target_cur_code)[0][0]
        result = self._dao.change_exchange_rates(exchange_rate_index, rate)
        if result:
            return self._dao.get_exchange_rates_by_code(base_cur_code, target_cur_code)
        return None