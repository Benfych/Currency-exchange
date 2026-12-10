from ..app_exception import AppException

class ExchangeRateNotFound(AppException):
    def __init__(self):
        super().__init__(404, "Обменный курс для пары не найден")

