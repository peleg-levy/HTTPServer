# --------------------------------------- Imports ----------------------------------------

from httpserver import HttpRequestHandler
from httpserver.utils import CLIENT_ADDRESS_FIELD, DATA_FIELD, REQUEST_FIELD, ParsedRequest, HttpRequest, NEWLINE
from httpserver.exceptions import BadRequest400
from urllib.parse import unquote
import os

# ---------------------------------------- Classes ----------------------------------------

class HttpParser:
    """
    Static class for parsing the HTTP request
    """

    HEADERS_DATA_SEPERATOR = 2 * NEWLINE
    HEADER_SEPERATOR = ":"
    SPACE = " "
    REQUEST_WITH_DATE_LENGTH = 2
    HTTP_REQUEST_PARAMETERS_NUM = 3

    @staticmethod
    def parse_request(request: str, client_addr: str) -> ParsedRequest:
        """
        Parse the HTTP request headers and data
        :return: The parsed request
        """

        parsed_request: ParsedRequest = {CLIENT_ADDRESS_FIELD: client_addr}

        # Check if there is data in the request
        splitted_request = request.split(HttpParser.HEADERS_DATA_SEPERATOR)
        if len(splitted_request) != HttpParser.REQUEST_WITH_DATE_LENGTH:
            parsed_request[DATA_FIELD] = ""
        else:
            parsed_request[DATA_FIELD] = splitted_request[1]
        request_headers = splitted_request[0]

        # The first header is the request
        request_headers = request_headers.split(NEWLINE)
        parsed_request[REQUEST_FIELD] = HttpParser._parse_request_header(request_headers[0])

        # Parse each header separately
        for header in request_headers[1:]:
            # Ignore headers that doesn't have :
            if HttpParser.HEADER_SEPERATOR not in header:
                continue

            name, value = header.split(HttpParser.HEADER_SEPERATOR, 1)
            parsed_request[name] = value

        return parsed_request

    @staticmethod
    def _parse_request_header(request_header: str) -> HttpRequest:
        """
        Parse the HTTP request header. For example: GET / HTTP/1.1
        :param request_header: The HTTP request header
        :return: The parsed header
        """

        splitted_request = request_header.split(HttpParser.SPACE)

        # There should be 3 parameters in the request
        if len(splitted_request) != HttpParser.HTTP_REQUEST_PARAMETERS_NUM:
            raise BadRequest400("Request header does not contain all parameters")

        # Resolve the requested path
        requested_path = unquote(splitted_request[1])
        current_path = os.getcwd()
        requested_path = current_path + requested_path

        # Prevent dir traversal
        if os.path.commonprefix((os.path.realpath(requested_path), current_path)) != current_path:
            requested_path = current_path

        return HttpRequest(splitted_request[0], requested_path, splitted_request[2])
