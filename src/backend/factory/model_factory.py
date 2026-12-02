from ..model import BaseCurrenciesModel, BaseExchangeRatesModel

class ModelFactory:

    @staticmethod
    def create_model(dao, model):
        if model == "CurrenciesModel":
            class CurrenciesModel(BaseCurrenciesModel):
                def __init__(self):
                    super().__init__(dao)

            return CurrenciesModel

        if model == "ExchangeRatesModel":
            pass







