from abc import ABC, abstractmethod


class ExchangeRatesDAO:
    """
    Абстрактный класс ExchangeRatesDAO

    """

    @abstractmethod
    def get_all_exchange_rates(self):
        pass

    @abstractmethod
    def get_exchange_rates_by_code(self):
        pass

    @abstractmethod
    def add_exchange_rates(self, code, name, sign):
        pass

