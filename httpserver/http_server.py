# ------------------------------------------ Imports --------------------------------------------
import socketserver

from httpserver import HttpRequestHandler
from httpserver.exceptions import HttpException
from httpserver.http_parser import HttpParser
import select

from httpserver.utils import NEWLINE


# ------------------------------------------ Classes -------------------------------------------
class TcpRequestHandler(socketserver.BaseRequestHandler):
    """
    Handles request from a single client and send back the responses
    """
    MAX_REQUEST_SIZE = 1024
    SOCKET_TIMEOUT = 5

    def handle(self):
        """
        Handle a single HTTP request from a client, and send back the response
        """
        client_request = self._recv_headers()

        try:
            parsed_request = HttpParser.parse_request(client_request, self.client_address[0], self.request)
            response = self.server.http_request_handler.handle(parsed_request)
            response = self._format_response(response)

        except HttpException as http_exception:
            response = self._format_error(http_exception)

        self.request.sendall(response)

    def _recv_headers(self) -> str:
        """
        Receive ALL the data from a socket, no matter how much data is sent
        :return: The data from the socket
        """

        data = ''

        while True:
            current_buffer = self.request.recv(self.MAX_REQUEST_SIZE).decode()
            data += current_buffer

            # The headers end with '\r\n\r\n'
            if 2*NEWLINE in current_buffer:
                break

        return data

    def _format_response(self, response) -> bytes:
        """
        Format the success response of the server
        :param response: The response body
        :return: The formatted response
        """

        return "HTTP/1.1 200 OK\r\n\r\n".encode() + response

    def _format_error(self, error: HttpException) -> bytes:
        """
       Format the error response of the server
       :param response: The response body
       :return: The formatted response
       """

        return ("HTTP/1.1 " + error.code + "\r\n\r\n" + str(error)).encode()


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
