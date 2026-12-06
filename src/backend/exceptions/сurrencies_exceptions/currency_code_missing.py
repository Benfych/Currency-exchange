from ..app_exception import AppException

class CurrencyCodeMissing(AppException):
    def __init__(self):
        super().__init__(400, "Код валюты отсутствует в адресе")




