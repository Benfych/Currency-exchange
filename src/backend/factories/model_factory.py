from ..model import currencies_model, exchange_rates_model

class ModelFactory:
    def __init__(self, bd_connect):
        self._BD = bd_connect

    def get_model(self, request):
        if request == "currencies":
            return currencies_model(self.bd)








