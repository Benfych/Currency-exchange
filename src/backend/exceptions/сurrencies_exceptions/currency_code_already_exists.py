from ..app_exception import AppException

class CurrencyCodeAlreadyExists(AppException):
    def __init__(self):
        super().__init__(409, "Валюта с таким кодом уже существует")
