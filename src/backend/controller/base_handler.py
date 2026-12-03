from http.server import BaseHTTPRequestHandler

from exceptions import BDUnavailable
from ..utils import Registry, ErrorBuilder
from ..view import CurrenciesView
from .data_object import DataObject

class Handler(BaseHTTPRequestHandler):
    def __init__(self, request, client_address, server):
        super().__init__(request, client_address, server)
        self._registry = Registry

    def do_GET(self):
        path = self.path.split(sep='/')[1::]
        if path[0] == "currencies":
            currencies_model = self._registry.get_model("currencies_model")
            currencies_view = self._registry.get_model("currencies_model")
            data_object = None
            try:
                model_data = currencies_model.get_all_currencies
                data_object = self.build_data_object(200, model_data)
                view_data = currencies_view.to_json(data_object)
            except BDUnavailable as error:
                data_object = ErrorBuilder.build_error(error.response_code, error.response_message)
                view_data = currencies_view(data_object)

            if model_data.response_code == 200:
                self.send_http_response(200, view_data)

            elif model_data.response_code == 500:
                self.send_http_response(500, view_data)

    def do_POST(self):
        path = self.path.split(sep='/')[1::]
        if path[0] == "currencies":
            pass

    def send_http_response(self, response_code, view_data):
        self.send_response(response_code)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(view_data.encode("UTF-8"))


    def build_data_object(self, response_code, data):
        data_object = DataObject
        data_object.data = data
        data_object.response_code = response_code
        return data_object

