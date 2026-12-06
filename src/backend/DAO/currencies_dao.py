from abc import ABC, abstractmethod


class CurrenciesDAO:
    """
    Абстрактный класс CurrenciesDAO

    """

    @abstractmethod
    def get_all(self):
        pass

    # @abstractmethod
    def get_currency_by_code(self):
        pass

    # @abstractmethod
    def add_currency(self, code, name, sign):
        pass

