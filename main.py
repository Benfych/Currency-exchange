from src.backend.factory import HandlerFactory, ModelFactory, ViewFactory
from src.backend.DAO import SQLiteCurrenciesDAO
from src.backend.view import View
from http.server import HTTPServer
from config import port, ip
from init_db import init_db

def main():
    server_port = int(port)
    server_ip = ip
    init_db()
    currencies_model = ModelFactory.create_model(SQLiteCurrenciesDAO,"CurrenciesModel")
    view = ViewFactory.create_view()

    webServer = HTTPServer((server_ip, server_port), HandlerFactory.create_handler(currencies_model, currencies_model, view))
    print(f"Сервер запущен: http://{server_ip}:{server_port}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        print("Работа сервера прервана")

    webServer.server_close()
    print("Сервер остановлен...")


if __name__ == '__main__':
    main()
