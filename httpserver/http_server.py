# ------------------------------------------ Imports --------------------------------------------
import socketserver

from httpserver import HttpRequestHandler
from httpserver.http_parser import HttpParser


# ------------------------------------------ Classes -------------------------------------------
class TcpRequestHandler(socketserver.BaseRequestHandler):
    """
    Handles request from a single client and send back the responses
    """
    MAX_REQUEST_SIZE = 1024

    def handle(self):
        """
        Handle a single HTTP request from a client, and send back the response
        """
        client_request = self.request.recv(self.MAX_REQUEST_SIZE).decode()

        parsed_request = HttpParser.parse_request(client_request, self.client_address[0])
        response = self.server.http_request_handler.handle(parsed_request)

        self.request.sendall(response)


class ThreadedTcpServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    """
    Multithreaded TCP server for handling all the HTTP clients
    """
    pass


class HttpServer:
    """
    The HTTP server. Start listening on a wanted host and port, and handles multiple clients in multiple threads
    """

    def __init__(self, host, port):
        self.host = host
        self.port = port

    def start(self):
        request_handler = HttpRequestHandler()

        with ThreadedTcpServer((self.host, self.port), TcpRequestHandler) as server:
            server.http_request_handler = request_handler
            server.serve_forever()
