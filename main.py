from src.backend.model import BaseCurrenciesModel, BaseExchangeRatesModel
from src.backend.factory import HandlerFactory, ModelFactory
from src.backend.DAO import SQLiteCurrenciesDAO
from http.server import HTTPServer
from config import port, ip
from init_db import init_db

def main():
    server_port = int(port)
    server_ip = ip
    init_db()

    currencies_model = ModelFactory.create_model(SQLiteCurrenciesDAO,"CurrenciesModel")


    webServer = HTTPServer((server_ip, server_port), HandlerFactory.create_handler(models["CurrenciesModel"], models["CurrenciesModel"]))
    print(f"Сервер запущен: http://{server_ip}:{server_port}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        print("Работа сервера прервана")

    webServer.server_close()
    print("Сервер остановлен...")


if __name__ == '__main__':
    main()
