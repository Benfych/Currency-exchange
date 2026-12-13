from src.backend.model import CurrenciesModel, ExchangeRatesModel, ExchangeCurrencyModel
from src.backend.view import CurrenciesView, ExchangeRatesView, ExchangeCurrencyView
from src.backend.controller import Handler
from src.backend.utils import Registry
from src.backend.DAO import SQLiteCurrenciesDAO, SQLiteExchangeRatesDao
from http.server import HTTPServer
from config import port, ip, sqlite_conf
from init_db import init_db


def main():
    server_port = int(port)
    server_ip = ip
    init_db()

    registry = Registry
    registry.add_model(CurrenciesModel)
    registry.add_model(ExchangeRatesModel)
    registry.add_model(ExchangeCurrencyModel)
    Registry.add_view(CurrenciesView)
    Registry.add_view(ExchangeRatesView)
    Registry.add_view(ExchangeCurrencyView)
    Registry.add_dao(SQLiteCurrenciesDAO, sqlite_conf)
    Registry.add_dao(SQLiteExchangeRatesDao, sqlite_conf)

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
