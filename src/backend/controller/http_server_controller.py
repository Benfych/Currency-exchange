from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        path = self.path.split(sep='/')[1::]
        if path[0] == "currencies":
            pass

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("Hello METANIT.COM".encode("utf-8"))

    def do_POST(self):
        pass


    def do_PATCH(self):
        pass


class HttpServerController:
    def __init__(self, CurrenciesModel, ExchangeRatesModel, CurrenciesView, ExchangeRatesView, ip, port):
        self.SERVER_IP = ip
        self.SERVER_PORT = port

        CURRENCIES_MODEL = CurrenciesModel
        EXCHANGE_RATES_MODEL = ExchangeRatesModel
        CURRENCIES_VIEW = CurrenciesView
        EXCHANGE_RATES_VIEW = ExchangeRatesView

    def server_start(self):

        webServer = HTTPServer((self.SERVER_IP, self.SERVER_PORT), Handler)  # type: ignore
        print(f"Сервер запущен: http://localhost:{self.SERVER_IP}")

        try:
            webServer.serve_forever()
        except KeyboardInterrupt:
            print("Работа сервера прервана")

        webServer.server_close()
        print("Сервер остановлен...")

