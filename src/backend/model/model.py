from abc import ABC

class Model(ABC):
    """
    Абстрактный класс моделей
    """
    def __init__(self, bd):
        self._BD = bd



