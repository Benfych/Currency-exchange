from abc import ABC, abstractmethod


class CurrenciesDAO:

    @abstractmethod
    def get_all(self):
        pass

    # @abstractmethod
    def get_currency_by_name(self):
        pass

    # @abstractmethod
    def add_currency(self):
        pass

