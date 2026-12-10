from ..app_exception import AppException

class BDUnavailable(AppException):
    def __init__(self):
        super().__init__(500, "База данных недоступна")

