from http.server import HTTPServer
from src.backend import Handler

class HttpServer:
    def __init__(self, ip, port):
        self._SERVER_IP = ip
        self._SERVER_PORT = port

    def server_start(self):
        webServer = HTTPServer((self.SERVER_IP, self.SERVER_PORT), Handler)  # type: ignore
        print(f"Сервер запущен: http://{self._SERVER_IP}:{self._SERVER_IP}")

        try:
            webServer.serve_forever()
        except KeyboardInterrupt:
            print("Работа сервера прервана")

        webServer.server_close()
        print("Сервер остановлен...")



