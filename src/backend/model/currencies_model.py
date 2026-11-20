from model import Model

class CurrenciesModel:
    def __init__(self, bd):
        super().__init__(bd)

    def get_all(self):
        result = self.bd.connect.execute("""SELECT * FROM Currencies""")
        

    def add(self):
        pass


