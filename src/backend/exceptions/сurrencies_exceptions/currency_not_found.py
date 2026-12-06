from ..app_exception import AppException

class CurrencyNotFound(AppException):
    def __init__(self):
        super().__init__(404, "Валюта не найдена")

