

class ServiceFactory:
    """
    Простая фабрика для создания сервисов
    """
    pass
    # @staticmethod
    # def create_service():

    #
    # services = {
    #     "1": mode()
    #
    #
    # }



class Model:
    def __init__(self, name):
        self.name = name


    def print_text(self):
        print(self.name)




services = {
    "1": Model("Ilja")


}

print(services["1"].print_text())