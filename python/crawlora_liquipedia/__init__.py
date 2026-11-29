"""Typed Liquipedia client for the Crawlora hosted API."""

from .platform import LiquipediaClient, AsyncLiquipediaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LiquipediaClient
AsyncClient = AsyncLiquipediaClient
__version__ = '0.4.0'
DISPLAY_NAME = 'Liquipedia'
PLATFORM = 'liquipedia'
CONTRACT_REVISION = 'sha256:60a5ba71c3dda987f49c43acb2cecfa5420171e78effc559476a8d79f48e2cd1'

__all__ = [
    "LiquipediaClient", "AsyncLiquipediaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
