from config import port, host_name
from http_server import HttpServer

def main():
    PORT = port
    IP = host_name
    server = HttpServer(IP, PORT)
    server.server_start()

if __name__ == '__main__':
    main()



