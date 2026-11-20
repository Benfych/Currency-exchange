from http.server import BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def __init__(self, request, client_address, server, bd, services):
        super().__init__(request, client_address, server)


    def do_GET(self):
        path = self.path.split(sep='/')[1::]

        if path[0] == "currencies":
            pass

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("Hello METANIT.COM".encode("utf-8"))

    def do_POST(self):
        path = self.path.split(sep='/')[1::]
        if path[0] == "currencies":
            pass



