"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class HLTBClient(CrawloraClient):
    """Synchronous HowLongToBeat API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-hltb-python/0.1.0')
        super().__init__(*args, **kwargs)

    def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def game_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-game-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-user-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def users(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hltb-users', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncHLTBClient(AsyncCrawloraClient):
    """Asynchronous HowLongToBeat API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-hltb-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-game-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-user-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def users(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hltb-users', params, response_type=response_type, timeout=timeout, headers=headers)
