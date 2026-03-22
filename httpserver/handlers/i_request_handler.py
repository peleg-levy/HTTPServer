# ------------------------------------------ Imports -------------------------------------------
from abc import ABC, abstractmethod


# ------------------------------------------- Classes --------------------------------------------
class IRequestHandler(ABC):
    """
    Abstract class for handling a single parsed HTTP request
    """

    @abstractmethod
    def handle_file(self, path: str) -> bytes:
        """
        Handle an HTTP request of a file
        :param path: The path to the file on the server
        :return: depends on the RequestHandler method (GET / POST / etc)
        """

    @abstractmethod
    def handle_dir(self, path: str) -> bytes:
        """
        Handle an HTTP request of a directory
        :param path: The path to the directory on the server
        :return: depends on the RequestHandler method (GET / POST / etc)
        """

    @property
    @abstractmethod
    def method_name(self) -> str:
        """
        Return the name of the HTTP method
        :return: The name of the HTTP method
        """
