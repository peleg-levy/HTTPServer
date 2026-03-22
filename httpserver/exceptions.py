from abc import ABC, abstractmethod


class HttpException(Exception, ABC):
    """
    General HTTP Exception
    """

    @property
    @abstractmethod
    def code(self) -> str:
        """
        HTTP error code
        """

class BadRequest400(HttpException):
    """
    400 Bad Request Http Exception
    """

    @property
    def code(self) -> str:
        """
        HTTP error code
        """
        return "400 Bad Request"

class NotFound404(HttpException):
    """
    404 Not Found Http Exception
    """

    @property
    def code(self) -> str:
        """
        HTTP error code
        """
        return "404 Not Found"