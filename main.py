from http.server import HTTPServer

from config import port, ip
from src.backend.bd.sqlite import connect

def main():
    server_port = port
    server_ip = ip
    BD = connect

    webServer = HTTPServer(SERVER_IP, SERVER_PORT, Handler)

    print(f"Сервер запущен: http://{SERVER_IP}:{SERVER_IP}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        print("Работа сервера прервана")

    webServer.server_close()
    print("Сервер остановлен...")


if __name__ == '__main__':
    main()
