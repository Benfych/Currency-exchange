from http.server import BaseHTTPRequestHandler

class BaseHandler(BaseHTTPRequestHandler):
    def __init__(self, request, client_address, server):
        super().__init__(request, client_address, server)
        self.currencies_model = None
        self.exchange_rate_model = None
        self.view = None

    def do_GET(self):
        path = self.path.split(sep='/')[1::]
        # if path[0] == "currencies":
        result = self.currencies_model.get_all_currencies()
        print(result)
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("Hello METANIT.COM".encode("utf-8"))


    def do_POST(self):
        path = self.path.split(sep='/')[1::]
        if path[0] == "currencies":
            pass

