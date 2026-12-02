from http.server import BaseHTTPRequestHandler
from ..view import CurrenciesView


class BaseHandler(BaseHTTPRequestHandler):
    def __init__(self, request, client_address, server):
        super().__init__(request, client_address, server)
        self.currencies_model = None
        self.exchange_rate_model = None

    def do_GET(self):
        path = self.path.split(sep='/')[1::]
        if path[0] == "currencies":
            try:
                model_data = self.currencies_model.get_all_currencies()
                view_data = CurrenciesView.to_json(model_data)
            except:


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




