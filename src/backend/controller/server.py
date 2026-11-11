from http.server import BaseHTTPRequestHandler, HTTPServer

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("Hello METANIT.COM".encode("utf-8"))

    def do_POST(self):
        pass


    def do_PATCH(self):
        pass


def server_start(host_name, server_port):
    # Настройки запуска
    host_name = host_name
    server_port = server_port

    # Инициализация сервера
    webServer = HTTPServer((host_name, server_port), MyHandler)
    print(f"Сервер запущен: http://localhost:{server_port}")

    try:
        # Бесконечный цикл прослушивания порта
        webServer.serve_forever()
    except KeyboardInterrupt:
        # остановка по Ctrl+C
        print("Работа сервера прервана")

    webServer.server_close()
    print("Сервер остановлен...")
