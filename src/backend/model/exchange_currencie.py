from .model import Model
from ..utils.registry import Registry

class ExchangeCurrency(Model):
    def __init__(self, dao):
        super().__init__(dao)
        self._exchange_rates_model = Registry.get_model("ExchangeRatesModel")

    def get_exchange_currency(self):
        pass