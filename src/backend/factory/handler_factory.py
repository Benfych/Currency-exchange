from controller import BaseHandler

class HandlerFactory:
    """
    Простая фабрика Handler, в которую пробрасываются уже

    """
    @staticmethod
    def create_handler(currencies_model, exchange_rate_model, view):

        class Handler(BaseHandler):
            def __init__(self, request,
                         client_address, server):
                self.currencies_model = currencies_model()
                self.exchange_rate_model = exchange_rate_model()
                self.view = view()
                super().__init__(request, client_address, server)

        return Handler

