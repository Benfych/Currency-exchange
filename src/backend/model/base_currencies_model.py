from .model import Model
from .data_object import DataObject
from ..exceptions import BDUnavailable

class BaseCurrenciesModel(Model):
    def __init__(self, dao):
        super().__init__(dao)

    def get_all_currencies(self):
            return self._dao.get_all()

    def get_currency_by_name(self):
        pass

    def add_new_currency(self):
        pass

