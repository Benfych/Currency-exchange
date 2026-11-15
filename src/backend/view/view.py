from abc import ABC, abstractmethod

class View(ABC):
    """
    абстрактный класс для view
    """

    def __init__(self):
        pass

    @abstractmethod
    def request(self):
        pass

