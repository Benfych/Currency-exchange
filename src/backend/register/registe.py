from typing import Self


class Register:
    """
    Патерн регистра, создан для удобнвого добавления model/view
    и получения их из handler



    """

    _instance = None

    def __new__(cls):

