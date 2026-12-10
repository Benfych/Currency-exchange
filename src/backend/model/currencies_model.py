from .model import Model
from ..exceptions import CurrencyNotFound, CurrencyCodeAlreadyExists

class CurrenciesModel(Model):
    def __init__(self, dao):
        super().__init__(dao)

    def get_all_currencies(self):
        return self._dao.get_all()

    def get_currency_by_code(self, code):
        result = self._dao.get_by_code(code)
        if len(result) == 0:
            raise CurrencyNotFound
        return result

    def add_new_currency(self, code, name, sign):
        unique_currency = self._dao.get_by_code(code)
        if len(unique_currency) != 0:
            raise CurrencyCodeAlreadyExists
        result = self._dao.add_currency(code, name, sign)
        if result:
            return self._dao.get_by_code(code)
        return None









