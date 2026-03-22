"""
General module utils
"""
from dataclasses import dataclass

# ------------------------------------------- Constants --------------------------------------
CLIENT_ADDRESS_FIELD = "Client-Addr"
DATA_FIELD = "Data"
REQUEST_FIELD = "Request"
CONTENT_LENGTH_FIELD = "Content-Length"

NEWLINE = "\r\n"

# ------------------------------------------ Types -------------------------------------------
type ParsedRequest = dict[str, str | HttpRequest]

# ---------------------------------------- Dataclasses ---------------------------------------
@dataclass
class HttpRequest:
    method: str
    path: str
    version: str
