from ..app_exception import AppException

class ExchangeRateAlreadyExists(AppException):
    def __init__(self):
        super().__init__(409, "Обменный курс с такими валютами уже существует")

