from http.server import BaseHTTPRequestHandler
from ..exceptions import BDUnavailable
from ..utils import Registry

class Handler(BaseHTTPRequestHandler):
    """
    Контроллер принимающий и реагирующий на HTTP-запросы

    Орудует:
        - model_data: содержит полезную нагрузку успешного запроса, получает из модели
        - error_data: содержит полезную нагрузку ответа с ошибкой, получает из объекта ошибки

    Формат обмена информацией: list[tuple[...]]

    """

    def __init__(self, request, client_address, server):
        self._registry = Registry
        super().__init__(request, client_address, server)

    def do_GET(self):
        # if path[0] == "currencies":
        path = self.path.split(sep='/')[1::]
        currencies_model = self._registry.get_model("CurrenciesModel")
        currencies_view = self._registry.get_view("CurrenciesView")

        try:
            model_data, response_code = currencies_model.get_all_currencies(), 200
        except BDUnavailable as error:
            error_data, response_code = error.get_error_data(), 500

        if response_code == 200:
            view_data = currencies_view.to_json_success(model_data)
            self.send_http_response(response_code, view_data)

        elif response_code == 500:
            view_data = currencies_view.to_json_error(error_data)
            self.send_http_response(response_code, view_data)




    def do_POST(self):
        path = self.path.split(sep='/')[1::]
        if path[0] == "currencies":
            pass

    def send_http_response(self, response_code, view_data):
        self.send_response(response_code)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(view_data.encode("UTF-8"))

