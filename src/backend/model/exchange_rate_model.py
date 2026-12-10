from .model import Model
from ..exceptions import ExchangeRateNotFound, ExchangeRateAlreadyExists

class ExchangeRatesModel(Model):
    def __init__(self, bd):
        super().__init__(bd)

    def get_all_exchange_rates(self):
        return self._dao.get_all_exchange_rates()

    def get_exchange_rates_by_code(self, base_cur_code, target_cur_code):
        result =  self._dao.get_exchange_rates_by_code(base_cur_code, target_cur_code)
        if len(result) == 0:
            raise ExchangeRateNotFound
        return result

    def add_exchange_rate(self, base_cur_code, target_cur_code, rate):
        unique_exchange_rate = self._dao.get_exchange_rates_by_code(base_cur_code, target_cur_code)
        if len(unique_exchange_rate) != 0:
            raise ExchangeRateAlreadyExists
        result = self._dao.add_exchange_rates(base_cur_code, target_cur_code, rate)
        if result:
            return self._dao.get_exchange_rates_by_code(base_cur_code, target_cur_code)
        return None