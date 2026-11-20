from ..service import CurrenciesService, ExchangeRateService


class ServiceFactory:
    """
    Простая фабрика для создания сервиса

    """

    @staticmethod
    def create_service(self, service_name):
        if isinstance(service_name, str):
            service_name = service_name.lower()
        else:
            raise TypeError("имя сервиса должно быть строкой")

        if service_name == "currencies_service":
            return CurrenciesService()


        else:
            return NameError("Указаного сервиса не найдено")

