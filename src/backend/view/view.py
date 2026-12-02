from abc import ABC, abstractmethod

class View(ABC):
    """
    абстрактный класс для view

    """
    def __init__(self, json_sample):
        json_sample = None


    @abstractmethod
    def to_json(self):
        pass






