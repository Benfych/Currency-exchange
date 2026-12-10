from .model import Model

class ExchangeRatesModel(Model):
    def __init__(self, bd):
        super().__init__(bd)

    def get_all_exchange_rates(self):
        return self._dao.get_all_exchange_rates()

    def get_exchange_rates_by_code(self, base_cur_code, target_cur_code):
        return self._dao.get_exchange_rates_by_code(base_cur_code, target_cur_code)

