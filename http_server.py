from http.server import HTTPServer
from src.backend import Handler
from src.backend import NoModelException, NoViewException

class HttpServer:
    def __init__(self, ip, port):
        self._SERVER_IP = ip
        self._SERVER_PORT = port

    def server_start(self):
        webServer = HTTPServer((self.SERVER_IP, self.SERVER_PORT), Handler)  # type: ignore
        print(f"Сервер запущен: http://localhost:{self._SERVER_IP}")

        try:
            webServer.serve_forever()
        except KeyboardInterrupt:
            print("Работа сервера прервана")

        except NoModelException as e:
            print(e)

        except NoViewException as e:
            print(e)

        webServer.server_close()
        print("Сервер остановлен...")
