from ..exceptions import CurrencyNotFound, CurrencyCodeAlreadyExists
from ..utils.registry import Registry

class CurrenciesModel:
    def __init__(self):
        self._currencies_dao = Registry.get_dao("SQLiteCurrenciesDAO")

    def get_all_currencies(self):
        return self._currencies_dao.get_all()

    def get_currency_by_code(self, code):
        result = self._currencies_dao.get_by_code(code)
        if len(result) == 0:
            raise CurrencyNotFound
        return result

    def add_new_currency(self, code, name, sign):
        unique_currency = self._currencies_dao.get_by_code(code)
        if len(unique_currency) != 0:
            raise CurrencyCodeAlreadyExists
        result = self._currencies_dao.add_currency(code, name, sign)
        if result:
            return self._currencies_dao.get_by_code(code)
        return None









