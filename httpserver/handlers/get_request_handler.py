# ------------------------------------------ Imports -------------------------------------------
from httpserver.handlers.i_request_handler import IRequestHandler
from httpserver.exceptions import NotFound404
import os

from httpserver.utils import NEWLINE


# ------------------------------------------- Classes --------------------------------------------
class GetRequestHandler(IRequestHandler):
    """
    Handling HTTP GET requests
    """

    def handle_file(self, path: str) -> bytes:
        """
        Handle a GET request of a file
        :param path: The path to the file on the server
        :return: The content of the file
        """

        try:
            with open(path, "rb") as file:
                return file.read()
        except FileNotFoundError:
            raise NotFound404("File not found")

    def handle_dir(self, path: str) -> bytes:
        """
        Handle a GET request of a directory
        :param path: The path to the directory on the server
        :return: A directory listing of the directory
        """

        try:
            dir_list = os.listdir(path)
            return NEWLINE.join(dir_list).encode()
        except OSError:
            raise NotFound404("Directory not found")

    @property
    def method_name(self) -> str:
        """
        Return the name of the HTTP method
        :return: The name of the HTTP method
        """
        return "GET"
