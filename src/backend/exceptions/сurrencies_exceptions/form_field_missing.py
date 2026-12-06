from ..app_exception import AppException

class FormFieldMissing(AppException):
    def __init__(self):
        super().__init__(400, "Отсутствует нужное поле формы")




