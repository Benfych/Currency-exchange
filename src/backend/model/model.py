from abc import ABC

class Model(ABC):
    """
    Абстрактный класс моделей
    """
    def __init__(self, dao):
        self._dao = dao()



