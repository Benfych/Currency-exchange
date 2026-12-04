from src.backend.model import CurrenciesModel, ExchangeRatesModel
from src.backend.view import CurrenciesView, ExchangeRateView
from src.backend.controller import Handler
from src.backend.utils import Registry
from src.backend.DAO import SQLiteCurrenciesDAO
from http.server import HTTPServer
from config import port, ip
from init_db import init_db


def main():
    server_port = int(port)
    server_ip = ip
    init_db()

    registry = Registry
    registry.add_model("CurrenciesModel", CurrenciesModel, SQLiteCurrenciesDAO)
    Registry.add_view("CurrenciesView", CurrenciesView)

    webServer = HTTPServer((server_ip, server_port), Handler)


    print(f"Сервер запущен: http://{server_ip}:{server_port}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        print("Работа сервера прервана")

    webServer.server_close()
    print("Сервер остановлен...")


if __name__ == '__main__':
    main()
