"""Typed HowLongToBeat client for the Crawlora hosted API."""

from .platform import HLTBClient, AsyncHLTBClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = HLTBClient
AsyncClient = AsyncHLTBClient
__version__ = '0.1.0'
DISPLAY_NAME = 'HowLongToBeat'
PLATFORM = 'hltb'
CONTRACT_REVISION = 'sha256:6f8268205938de2112e0cca60518267391177b9633ae86b7d32f7e22c3b31bdc'

__all__ = [
    "HLTBClient", "AsyncHLTBClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
