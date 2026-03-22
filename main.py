# ------------------------------------------ Imports --------------------------------------------
from httpserver import HttpServer

# ------------------------------------------ Constants -----------------------------------------
HOST = 'localhost'
PORT = 80

# ------------------------------------------ Main --------------------------------------------
def main():
    http_server = HttpServer(HOST, PORT)
    http_server.start()

if __name__ == '__main__':
    main()