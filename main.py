import configparser


def main():
    config = configparser.ConfigParser()
    config.read("config.ini")
    port = int(config.get("SERVER", "port"))
    hostname = config.get("SERVER", "host_name")
    server.server_start(hostname, port)


if __name__ == '__main__':
    main()
