from abc import ABC, abstractmethod

class View(ABC):
    """
    абстрактный класс для view

    """
    @abstractmethod
    def to_json_success(self):
        """
        Абстрактый метод, сериализующий успешный ответ

        """
        pass

    @abstractmethod
    def to_json_error(self):
        """
        Абстрактый метод, сериализующий ответ с ошибкой

        """
        pass





