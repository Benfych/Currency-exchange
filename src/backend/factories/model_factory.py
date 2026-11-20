from ..model import CurrenciesModel, ExchangeRatesModel

class ModelFactory:
    """
    Простая фабрика для создания моделей
    """

    @staticmethod
    def create_model(self, model_name, bd):
        if isinstance(model_name, str):
            model_name = model_name.lower()
        else:
            raise TypeError("Имя модели должно быть строкой")

        if model_name == "CurrenciesModel":
            return CurrenciesModel(bd)
        if model_name == "ExchangeRatesModel":
            return ExchangeRatesModel(bd)



        else:
            return NameError("Указаной модели не найдено")

