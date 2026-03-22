# ------------------------------ Imports ----------------------------------------
import logging
import os.path

from httpserver.handlers.get_request_handler import GetRequestHandler
from httpserver.handlers.i_request_handler import IRequestHandler
from httpserver.exceptions import NotFound404, BadRequest400, HttpException
from httpserver.utils import CLIENT_ADDRESS_FIELD, ParsedRequest, REQUEST_FIELD, HttpRequest


# -------------------------------- Classes ----------------------------------------
class HttpRequestHandler:
    """
    Handle a generic HTTP request, and pass it to the
    """
    # Class constants
    LOGGER_NAME = "RequestHandler"
    LOGFILE_NAME = "requests.log"
    LOG_FORMAT = "%(asctime)s - %(message)s"

    USER_AGENT_FIELD = "User-Agent"
    FIELD_DEFAULT = "Unknown"

    def __init__(self):
        # Setup the logger
        self.logger = logging.getLogger(self.LOGGER_NAME)
        logging.basicConfig(filename=self.LOGFILE_NAME, format=self.LOG_FORMAT, level=logging.DEBUG)

        self.request_handlers: list[IRequestHandler] = [
            GetRequestHandler()
        ]

    def handle(self, request: ParsedRequest) -> bytes:
        """
        Handle a generic HTTP request, and pass it the correct request handler
        :param request: The httpserver request
        :return: The binary HTTP response
        """

        # Log the client address and user agent
        client_address = request.get(CLIENT_ADDRESS_FIELD, self.FIELD_DEFAULT)
        user_agent = request.get(self.USER_AGENT_FIELD, self.FIELD_DEFAULT)
        request = request.get(REQUEST_FIELD)

        self.logger.info(f"Client address: {client_address}, User-Agent: {user_agent}")

        # Handle the request based on the method
        response = None

        try:
            for request_handler in self.request_handlers:
                if request.method == request_handler.method_name:
                    # Check if the path is file or dir, and call the corresponding method
                    if os.path.isfile(request.path):
                        response = request_handler.handle_file(request.path)
                    elif os.path.isdir(request.path):
                        response = request_handler.handle_dir(request.path)
                    else:
                        raise NotFound404(f"Resource not found: {request.path}")

            if response is None:
                raise BadRequest400(f"Invalid method: {request.method}")

            return self.format_response(response, request)

        except HttpException as http_exception:
            return self.format_error(http_exception, request)

    def format_response(self, response, request: HttpRequest) -> bytes:
        """
        Format the success response of the server
        :param response: The response body
        :param request: The http request of the client
        :return: The formatted response
        """

        return request.version.encode() + " 200 OK\r\n\r\n".encode() + response

    def format_error(self, error: HttpException, request: HttpRequest) -> bytes:
        """
       Format the error response of the server
       :param response: The response body
       :param request: The http request of the client
       :return: The formatted response
       """

        return (request.version + " " + error.code + "\r\n\r\n" + str(error)).encode()


