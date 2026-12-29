from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelHltbUserSearch = TypedDict('ModelHltbUserSearch', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'page_total': NotRequired[int],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'total': NotRequired[int],
    'users': NotRequired[list[ModelHltbUserSearchRow]],
}, total=False)

ModelHltbUserSearchRow = TypedDict('ModelHltbUserSearchRow', {
    'avatar': NotRequired[str],
    'avatar_url': NotRequired[str],
    'backlog': NotRequired[int],
    'birthday': NotRequired[str],
    'completed': NotRequired[int],
    'donated': NotRequired[int],
    'first_sign_in': NotRequired[str],
    'gender': NotRequired[str],
    'last_sign_in': NotRequired[str],
    'location': NotRequired[str],
    'posts': NotRequired[int],
    'profile_url': NotRequired[str],
    'user_id': NotRequired[int],
    'user_name': NotRequired[str],
}, total=False)

ModelHltbUserStats = TypedDict('ModelHltbUserStats', {
    'badges': NotRequired[dict[str, int]],
    'extras': NotRequired[dict[str, Any]],
    'female': NotRequired[int],
    'male': NotRequired[int],
    'most_backlogs': NotRequired[list[ModelHltbUserStatRow]],
    'most_completions': NotRequired[list[ModelHltbUserStatRow]],
    'most_discussion_posts': NotRequired[list[ModelHltbUserStatRow]],
    'most_retired': NotRequired[list[ModelHltbUserStatRow]],
    'total_users': NotRequired[str],
}, total=False)

ModelHltbUserStatRow = TypedDict('ModelHltbUserStatRow', {
    'profile_url': NotRequired[str],
    'stat': NotRequired[int],
    'user_id': NotRequired[int],
    'user_name': NotRequired[str],
}, total=False)

ModelHltbReviews = TypedDict('ModelHltbReviews', {
    'extras': NotRequired[dict[str, Any]],
    'game_id': NotRequired[int],
    'game_name': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'page_total': NotRequired[int],
    'platform_scores': NotRequired[list[ModelHltbPlatformReviewScore]],
    'reviews': NotRequired[list[ModelHltbReview]],
    'sort': NotRequired[str],
    'total': NotRequired[int],
    'user_id': NotRequired[int],
    'user_name': NotRequired[str],
}, total=False)

ModelHltbReview = TypedDict('ModelHltbReview', {
    'admin_omit': NotRequired[int],
    'avatar': NotRequired[str],
    'avatar_url': NotRequired[str],
    'backlog': NotRequired[bool],
    'completed': NotRequired[bool],
    'completed_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'game_id': NotRequired[int],
    'game_image_url': NotRequired[str],
    'game_name': NotRequired[str],
    'id': NotRequired[int],
    'invested_pro': NotRequired[int],
    'invested_sp': NotRequired[int],
    'platform': NotRequired[str],
    'play_count': NotRequired[int],
    'playing': NotRequired[bool],
    'private': NotRequired[int],
    'profile_url': NotRequired[str],
    'replay': NotRequired[bool],
    'retired': NotRequired[bool],
    'score': NotRequired[int],
    'text': NotRequired[str],
    'updated_at': NotRequired[str],
    'user_id': NotRequired[int],
    'user_name': NotRequired[str],
}, total=False)

ModelHltbPlatformReviewScore = TypedDict('ModelHltbPlatformReviewScore', {
    'platform': NotRequired[str],
    'score': NotRequired[float],
}, total=False)

ModelHltbStats = TypedDict('ModelHltbStats', {
    'avg_rating': NotRequired[int],
    'avg_time': NotRequired[str],
    'categories': NotRequired[ModelHltbStatCategories],
    'extras': NotRequired[dict[str, Any]],
    'filters': NotRequired[ModelHltbStatsFilters],
    'platforms': NotRequired[list[ModelHltbStatPlatform]],
    'playthroughs': NotRequired[str],
    'popular_games': NotRequired[list[ModelHltbStatPopularGame]],
    'total_releases': NotRequired[int],
    'years': NotRequired[list[ModelHltbStatYear]],
}, total=False)

ModelHltbStatYear = TypedDict('ModelHltbStatYear', {
    'count': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelHltbStatPopularGame = TypedDict('ModelHltbStatPopularGame', {
    'id': NotRequired[int],
    'platform': NotRequired[str],
    'popular': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelHltbStatPlatform = TypedDict('ModelHltbStatPlatform', {
    'count': NotRequired[int],
    'platform': NotRequired[str],
}, total=False)

ModelHltbStatsFilters = TypedDict('ModelHltbStatsFilters', {
    'flows': NotRequired[list[str]],
    'genres': NotRequired[list[str]],
    'perspectives': NotRequired[list[str]],
    'platforms': NotRequired[list[str]],
    'years': NotRequired[list[str]],
}, total=False)

ModelHltbStatCategories = TypedDict('ModelHltbStatCategories', {
    'best_rated': NotRequired[list[ModelHltbStatGame]],
    'longest': NotRequired[list[ModelHltbStatGame]],
    'most_backlogged': NotRequired[list[ModelHltbStatGame]],
    'most_completed': NotRequired[list[ModelHltbStatGame]],
    'most_retired': NotRequired[list[ModelHltbStatGame]],
    'most_reviews': NotRequired[list[ModelHltbStatGame]],
    'most_speedruns': NotRequired[list[ModelHltbStatGame]],
    'shortest': NotRequired[list[ModelHltbStatGame]],
    'top_playing': NotRequired[list[ModelHltbStatGame]],
    'worst_rated': NotRequired[list[ModelHltbStatGame]],
}, total=False)

ModelHltbStatGame = TypedDict('ModelHltbStatGame', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'stat': NotRequired[int],
}, total=False)

ModelHltbSearch = TypedDict('ModelHltbSearch', {
    'extras': NotRequired[dict[str, Any]],
    'games': NotRequired[list[ModelHltbSearchGame]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'page_total': NotRequired[int],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelHltbSearchGame = TypedDict('ModelHltbSearchGame', {
    'alias': NotRequired[str],
    'counts': NotRequired[ModelHltbSearchCounts],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'platform': NotRequired[str],
    'popularity': NotRequired[int],
    'release_year': NotRequired[int],
    'review_score': NotRequired[int],
    'times': NotRequired[ModelHltbSearchTimes],
    'type': NotRequired[str],
}, total=False)

ModelHltbSearchTimes = TypedDict('ModelHltbSearchTimes', {
    'all_styles': NotRequired[ModelHltbPlayTime],
    'completionist': NotRequired[ModelHltbPlayTime],
    'main': NotRequired[ModelHltbPlayTime],
    'main_plus_extras': NotRequired[ModelHltbPlayTime],
}, total=False)

ModelHltbPlayTime = TypedDict('ModelHltbPlayTime', {
    'sample_count': NotRequired[int],
    'seconds': NotRequired[int],
}, total=False)

ModelHltbSearchCounts = TypedDict('ModelHltbSearchCounts', {
    'backlog': NotRequired[int],
    'completed': NotRequired[int],
    'playing': NotRequired[int],
    'retired': NotRequired[int],
    'reviews': NotRequired[int],
    'speedruns': NotRequired[int],
}, total=False)

ModelHltbPopular = TypedDict('ModelHltbPopular', {
    'extras': NotRequired[dict[str, Any]],
    'game_pass': NotRequired[list[dict[str, Any]]],
    'games': NotRequired[list[ModelHltbPopularGame]],
    'page_metadata': NotRequired[dict[str, Any]],
}, total=False)

ModelHltbPopularGame = TypedDict('ModelHltbPopularGame', {
    'aliases': NotRequired[list[str]],
    'community': NotRequired[ModelHltbPopularCommunity],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'popularity': NotRequired[int],
    'release_year': NotRequired[int],
    'time_estimates': NotRequired[ModelHltbTimeEstimates],
    'type': NotRequired[str],
}, total=False)

ModelHltbTimeEstimates = TypedDict('ModelHltbTimeEstimates', {
    'all_styles': NotRequired[ModelHltbTimeEstimate],
    'completionist': NotRequired[ModelHltbTimeEstimate],
    'main': NotRequired[ModelHltbTimeEstimate],
    'main_plus_extras': NotRequired[ModelHltbTimeEstimate],
}, total=False)

ModelHltbTimeEstimate = TypedDict('ModelHltbTimeEstimate', {
    'average_seconds': NotRequired[int],
    'high_seconds': NotRequired[int],
    'low_seconds': NotRequired[int],
    'median_seconds': NotRequired[int],
    'sample_count': NotRequired[int],
    'seconds': NotRequired[int],
}, total=False)

ModelHltbPopularCommunity = TypedDict('ModelHltbPopularCommunity', {
    'backlog_count': NotRequired[int],
    'completed_count': NotRequired[int],
    'playing_count': NotRequired[int],
    'retired_count': NotRequired[int],
    'review_count': NotRequired[int],
    'review_score': NotRequired[int],
}, total=False)

ModelHltbListSearch = TypedDict('ModelHltbListSearch', {
    'extras': NotRequired[dict[str, Any]],
    'lists': NotRequired[list[ModelHltbListSearchRow]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'page_total': NotRequired[int],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelHltbListSearchRow = TypedDict('ModelHltbListSearchRow', {
    'description': NotRequired[str],
    'follows': NotRequired[int],
    'game_images': NotRequired[list[str]],
    'length_avg_seconds': NotRequired[float],
    'length_total_seconds': NotRequired[float],
    'list_id': NotRequired[int],
    'name': NotRequired[str],
    'owner_name': NotRequired[str],
    'owner_rights': NotRequired[int],
    'owner_url': NotRequired[str],
    'total_dlc': NotRequired[int],
    'total_games': NotRequired[int],
}, total=False)

ModelHltbGame = TypedDict('ModelHltbGame', {
    'added_stats_at': NotRequired[str],
    'aliases': NotRequired[list[str]],
    'community': NotRequired[ModelHltbCommunity],
    'completion_levels': NotRequired[ModelHltbCompletionLevels],
    'content_ratings': NotRequired[ModelHltbContentRatings],
    'custom_count': NotRequired[int],
    'developers': NotRequired[list[str]],
    'discussion_count': NotRequired[int],
    'external_ids': NotRequired[ModelHltbExternalIds],
    'extra_time_estimates': NotRequired[ModelHltbExtraTimeEstimates],
    'extras': NotRequired[dict[str, Any]],
    'genres': NotRequired[list[str]],
    'id': NotRequired[int],
    'ign_map': NotRequired[dict[str, Any]],
    'ign_wiki_nav': NotRequired[list[dict[str, Any]]],
    'ign_wiki_slug': NotRequired[str],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'page_metadata': NotRequired[dict[str, Any]],
    'parent_id': NotRequired[int],
    'platform_estimates': NotRequired[list[dict[str, Any]]],
    'platform_groups': NotRequired[list[dict[str, Any]]],
    'platforms': NotRequired[list[str]],
    'publishers': NotRequired[list[str]],
    'related_lists': NotRequired[list[dict[str, Any]]],
    'relationships': NotRequired[list[dict[str, Any]]],
    'release_dates': NotRequired[ModelHltbReleaseDates],
    'summary': NotRequired[str],
    'time_estimates': NotRequired[ModelHltbTimeEstimates],
    'type': NotRequired[str],
    'user_reviews': NotRequired[dict[str, Any]],
}, total=False)

ModelHltbReleaseDates = TypedDict('ModelHltbReleaseDates', {
    'europe': NotRequired[str],
    'japan': NotRequired[str],
    'north_america': NotRequired[str],
    'world': NotRequired[str],
}, total=False)

ModelHltbExtraTimeEstimates = TypedDict('ModelHltbExtraTimeEstimates', {
    'co_op': NotRequired[ModelHltbTimeEstimate],
    'multiplayer': NotRequired[ModelHltbTimeEstimate],
    'speedrun': NotRequired[ModelHltbTimeEstimate],
    'speedrun_100': NotRequired[ModelHltbTimeEstimate],
}, total=False)

ModelHltbExternalIds = TypedDict('ModelHltbExternalIds', {
    'ign': NotRequired[str],
    'itch': NotRequired[int],
    'steam': NotRequired[int],
    'steam_alt': NotRequired[int],
}, total=False)

ModelHltbContentRatings = TypedDict('ModelHltbContentRatings', {
    'cero': NotRequired[str],
    'esrb': NotRequired[str],
    'pegi': NotRequired[str],
}, total=False)

ModelHltbCompletionLevels = TypedDict('ModelHltbCompletionLevels', {
    'co_op': NotRequired[int],
    'combined': NotRequired[int],
    'multiplayer': NotRequired[int],
    'platform': NotRequired[int],
    'single_player': NotRequired[int],
    'speedrun': NotRequired[int],
}, total=False)

ModelHltbCommunity = TypedDict('ModelHltbCommunity', {
    'backlog_count': NotRequired[int],
    'completed_count': NotRequired[int],
    'playing_count': NotRequired[int],
    'replay_count': NotRequired[int],
    'retired_count': NotRequired[int],
    'review_count': NotRequired[int],
    'review_score': NotRequired[int],
    'total_count': NotRequired[int],
}, total=False)

ModelHltbFilterCatalog = TypedDict('ModelHltbFilterCatalog', {
    'flows': NotRequired[list[str]],
    'game_pass_filters': NotRequired[list[ModelHltbFilterOption]],
    'game_review_sorts': NotRequired[list[str]],
    'genres': NotRequired[list[str]],
    'list_sorts': NotRequired[list[str]],
    'modes': NotRequired[list[str]],
    'modifiers': NotRequired[list[ModelHltbFilterOption]],
    'perspectives': NotRequired[list[str]],
    'platforms': NotRequired[list[str]],
    'range_categories': NotRequired[list[ModelHltbFilterOption]],
    'sort_categories': NotRequired[list[ModelHltbFilterOption]],
    'user_review_sorts': NotRequired[list[str]],
    'user_sorts': NotRequired[list[str]],
    'years': NotRequired[list[str]],
}, total=False)

ModelHltbFilterOption = TypedDict('ModelHltbFilterOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

HltbFiltersResponse = ModelHltbFilterCatalog
HltbFiltersParams = TypedDict('HltbFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HltbGameReviewsResponse = ModelHltbReviews
HltbGameReviewsParams = TypedDict('HltbGameReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'sort': NotRequired[Literal['latest', 'score']],
    'page': NotRequired[int],
}, total=False)

HltbGameResponse = ModelHltbGame
HltbGameParams = TypedDict('HltbGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

HltbListsResponse = ModelHltbListSearch
HltbListsParams = TypedDict('HltbListsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['follows', 'updated', 'totalgames', 'totallength', 'name']],
}, total=False)

HltbPopularResponse = ModelHltbPopular
HltbPopularParams = TypedDict('HltbPopularParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HltbSearchResponse = ModelHltbSearch
HltbSearchParams = TypedDict('HltbSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[str],
    'range_category': NotRequired[str],
    'min_hours': NotRequired[int],
    'max_hours': NotRequired[int],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
    'modifier': NotRequired[str],
    'game_pass': NotRequired[bool],
}, total=False)

HltbStatsResponse = ModelHltbStats
HltbStatsParams = TypedDict('HltbStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
}, total=False)

HltbUserReviewsResponse = ModelHltbReviews
HltbUserReviewsParams = TypedDict('HltbUserReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user': Required[str],
    'sort': NotRequired[Literal['latest', 'score', 'completion', 'alphabetical']],
    'page': NotRequired[int],
}, total=False)

HltbUserStatsResponse = ModelHltbUserStats
HltbUserStatsParams = TypedDict('HltbUserStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HltbUsersResponse = ModelHltbUserSearch
HltbUsersParams = TypedDict('HltbUsersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['postcount', 'name', 'gender', 'numbacklog', 'numcomp']],
}, total=False)

class HltbGroup:
    @overload
    def filters(self, **params: Unpack[HltbFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[HltbFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[HltbFiltersDefaultParams]) -> HltbFiltersResponse: ...
    @overload
    def game_reviews(self, **params: Unpack[HltbGameReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def game_reviews(self, **params: Unpack[HltbGameReviewsTextResponseParams]) -> str: ...
    @overload
    def game_reviews(self, **params: Unpack[HltbGameReviewsDefaultParams]) -> HltbGameReviewsResponse: ...
    @overload
    def game(self, **params: Unpack[HltbGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[HltbGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[HltbGameDefaultParams]) -> HltbGameResponse: ...
    @overload
    def lists(self, **params: Unpack[HltbListsStreamParams]) -> BinaryIO: ...
    @overload
    def lists(self, **params: Unpack[HltbListsTextResponseParams]) -> str: ...
    @overload
    def lists(self, **params: Unpack[HltbListsDefaultParams]) -> HltbListsResponse: ...
    @overload
    def popular(self, **params: Unpack[HltbPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[HltbPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[HltbPopularDefaultParams]) -> HltbPopularResponse: ...
    @overload
    def search(self, **params: Unpack[HltbSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[HltbSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[HltbSearchDefaultParams]) -> HltbSearchResponse: ...
    @overload
    def stats(self, **params: Unpack[HltbStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[HltbStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[HltbStatsDefaultParams]) -> HltbStatsResponse: ...
    @overload
    def user_reviews(self, **params: Unpack[HltbUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def user_reviews(self, **params: Unpack[HltbUserReviewsTextResponseParams]) -> str: ...
    @overload
    def user_reviews(self, **params: Unpack[HltbUserReviewsDefaultParams]) -> HltbUserReviewsResponse: ...
    @overload
    def user_stats(self, **params: Unpack[HltbUserStatsStreamParams]) -> BinaryIO: ...
    @overload
    def user_stats(self, **params: Unpack[HltbUserStatsTextResponseParams]) -> str: ...
    @overload
    def user_stats(self, **params: Unpack[HltbUserStatsDefaultParams]) -> HltbUserStatsResponse: ...
    @overload
    def users(self, **params: Unpack[HltbUsersStreamParams]) -> BinaryIO: ...
    @overload
    def users(self, **params: Unpack[HltbUsersTextResponseParams]) -> str: ...
    @overload
    def users(self, **params: Unpack[HltbUsersDefaultParams]) -> HltbUsersResponse: ...

OperationId = Literal[
    'hltb-filters',
    'hltb-game-reviews',
    'hltb-game',
    'hltb-lists',
    'hltb-popular',
    'hltb-search',
    'hltb-stats',
    'hltb-user-reviews',
    'hltb-user-stats',
    'hltb-users',
]

class CrawloraClient:
    hltb: HltbGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-filters'],
        params: HltbFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-game-reviews'],
        params: HltbGameReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbGameReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-game'],
        params: HltbGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-lists'],
        params: HltbListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbListsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-popular'],
        params: HltbPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbPopularResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-search'],
        params: HltbSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-stats'],
        params: HltbStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-user-reviews'],
        params: HltbUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbUserReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-user-stats'],
        params: HltbUserStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbUserStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltb-users'],
        params: HltbUsersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbUsersResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-filters'],
        params: HltbFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-game-reviews'],
        params: HltbGameReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbGameReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-game'],
        params: HltbGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-lists'],
        params: HltbListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbListsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-popular'],
        params: HltbPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbPopularResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-search'],
        params: HltbSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-stats'],
        params: HltbStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-user-reviews'],
        params: HltbUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbUserReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-user-stats'],
        params: HltbUserStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbUserStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltb-users'],
        params: HltbUsersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltbUsersResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class HLTBClient(CrawloraClient):
    def __enter__(self) -> HLTBClient: ...
    @overload
    def filters(self, **params: Unpack[HltbFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[HltbFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[HltbFiltersDefaultParams]) -> HltbFiltersResponse: ...
    @overload
    def game_reviews(self, **params: Unpack[HltbGameReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def game_reviews(self, **params: Unpack[HltbGameReviewsTextResponseParams]) -> str: ...
    @overload
    def game_reviews(self, **params: Unpack[HltbGameReviewsDefaultParams]) -> HltbGameReviewsResponse: ...
    @overload
    def game(self, **params: Unpack[HltbGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[HltbGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[HltbGameDefaultParams]) -> HltbGameResponse: ...
    @overload
    def lists(self, **params: Unpack[HltbListsStreamParams]) -> BinaryIO: ...
    @overload
    def lists(self, **params: Unpack[HltbListsTextResponseParams]) -> str: ...
    @overload
    def lists(self, **params: Unpack[HltbListsDefaultParams]) -> HltbListsResponse: ...
    @overload
    def popular(self, **params: Unpack[HltbPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[HltbPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[HltbPopularDefaultParams]) -> HltbPopularResponse: ...
    @overload
    def search(self, **params: Unpack[HltbSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[HltbSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[HltbSearchDefaultParams]) -> HltbSearchResponse: ...
    @overload
    def stats(self, **params: Unpack[HltbStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[HltbStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[HltbStatsDefaultParams]) -> HltbStatsResponse: ...
    @overload
    def user_reviews(self, **params: Unpack[HltbUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def user_reviews(self, **params: Unpack[HltbUserReviewsTextResponseParams]) -> str: ...
    @overload
    def user_reviews(self, **params: Unpack[HltbUserReviewsDefaultParams]) -> HltbUserReviewsResponse: ...
    @overload
    def user_stats(self, **params: Unpack[HltbUserStatsStreamParams]) -> BinaryIO: ...
    @overload
    def user_stats(self, **params: Unpack[HltbUserStatsTextResponseParams]) -> str: ...
    @overload
    def user_stats(self, **params: Unpack[HltbUserStatsDefaultParams]) -> HltbUserStatsResponse: ...
    @overload
    def users(self, **params: Unpack[HltbUsersStreamParams]) -> BinaryIO: ...
    @overload
    def users(self, **params: Unpack[HltbUsersTextResponseParams]) -> str: ...
    @overload
    def users(self, **params: Unpack[HltbUsersDefaultParams]) -> HltbUsersResponse: ...

class AsyncHLTBClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncHLTBClient: ...
    hltb: _AsyncHltbGroup
    @overload
    async def filters(self, **params: Unpack[HltbFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[HltbFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[HltbFiltersDefaultParams]) -> HltbFiltersResponse: ...
    @overload
    async def game_reviews(self, **params: Unpack[HltbGameReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def game_reviews(self, **params: Unpack[HltbGameReviewsTextResponseParams]) -> str: ...
    @overload
    async def game_reviews(self, **params: Unpack[HltbGameReviewsDefaultParams]) -> HltbGameReviewsResponse: ...
    @overload
    async def game(self, **params: Unpack[HltbGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[HltbGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[HltbGameDefaultParams]) -> HltbGameResponse: ...
    @overload
    async def lists(self, **params: Unpack[HltbListsStreamParams]) -> BinaryIO: ...
    @overload
    async def lists(self, **params: Unpack[HltbListsTextResponseParams]) -> str: ...
    @overload
    async def lists(self, **params: Unpack[HltbListsDefaultParams]) -> HltbListsResponse: ...
    @overload
    async def popular(self, **params: Unpack[HltbPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[HltbPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[HltbPopularDefaultParams]) -> HltbPopularResponse: ...
    @overload
    async def search(self, **params: Unpack[HltbSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[HltbSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[HltbSearchDefaultParams]) -> HltbSearchResponse: ...
    @overload
    async def stats(self, **params: Unpack[HltbStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[HltbStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[HltbStatsDefaultParams]) -> HltbStatsResponse: ...
    @overload
    async def user_reviews(self, **params: Unpack[HltbUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_reviews(self, **params: Unpack[HltbUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def user_reviews(self, **params: Unpack[HltbUserReviewsDefaultParams]) -> HltbUserReviewsResponse: ...
    @overload
    async def user_stats(self, **params: Unpack[HltbUserStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_stats(self, **params: Unpack[HltbUserStatsTextResponseParams]) -> str: ...
    @overload
    async def user_stats(self, **params: Unpack[HltbUserStatsDefaultParams]) -> HltbUserStatsResponse: ...
    @overload
    async def users(self, **params: Unpack[HltbUsersStreamParams]) -> BinaryIO: ...
    @overload
    async def users(self, **params: Unpack[HltbUsersTextResponseParams]) -> str: ...
    @overload
    async def users(self, **params: Unpack[HltbUsersDefaultParams]) -> HltbUsersResponse: ...

class _AsyncHltbGroup:
    @overload
    async def filters(self, **params: Unpack[HltbFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[HltbFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[HltbFiltersDefaultParams]) -> HltbFiltersResponse: ...
    @overload
    async def game_reviews(self, **params: Unpack[HltbGameReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def game_reviews(self, **params: Unpack[HltbGameReviewsTextResponseParams]) -> str: ...
    @overload
    async def game_reviews(self, **params: Unpack[HltbGameReviewsDefaultParams]) -> HltbGameReviewsResponse: ...
    @overload
    async def game(self, **params: Unpack[HltbGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[HltbGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[HltbGameDefaultParams]) -> HltbGameResponse: ...
    @overload
    async def lists(self, **params: Unpack[HltbListsStreamParams]) -> BinaryIO: ...
    @overload
    async def lists(self, **params: Unpack[HltbListsTextResponseParams]) -> str: ...
    @overload
    async def lists(self, **params: Unpack[HltbListsDefaultParams]) -> HltbListsResponse: ...
    @overload
    async def popular(self, **params: Unpack[HltbPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[HltbPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[HltbPopularDefaultParams]) -> HltbPopularResponse: ...
    @overload
    async def search(self, **params: Unpack[HltbSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[HltbSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[HltbSearchDefaultParams]) -> HltbSearchResponse: ...
    @overload
    async def stats(self, **params: Unpack[HltbStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[HltbStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[HltbStatsDefaultParams]) -> HltbStatsResponse: ...
    @overload
    async def user_reviews(self, **params: Unpack[HltbUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_reviews(self, **params: Unpack[HltbUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def user_reviews(self, **params: Unpack[HltbUserReviewsDefaultParams]) -> HltbUserReviewsResponse: ...
    @overload
    async def user_stats(self, **params: Unpack[HltbUserStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_stats(self, **params: Unpack[HltbUserStatsTextResponseParams]) -> str: ...
    @overload
    async def user_stats(self, **params: Unpack[HltbUserStatsDefaultParams]) -> HltbUserStatsResponse: ...
    @overload
    async def users(self, **params: Unpack[HltbUsersStreamParams]) -> BinaryIO: ...
    @overload
    async def users(self, **params: Unpack[HltbUsersTextResponseParams]) -> str: ...
    @overload
    async def users(self, **params: Unpack[HltbUsersDefaultParams]) -> HltbUsersResponse: ...

HltbFiltersDefaultParams = TypedDict('HltbFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HltbFiltersTextResponseParams = TypedDict('HltbFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HltbFiltersStreamParams = TypedDict('HltbFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HltbGameReviewsDefaultParams = TypedDict('HltbGameReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'sort': NotRequired[Literal['latest', 'score']],
    'page': NotRequired[int],
}, total=False)

HltbGameReviewsTextResponseParams = TypedDict('HltbGameReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'sort': NotRequired[Literal['latest', 'score']],
    'page': NotRequired[int],
}, total=False)

HltbGameReviewsStreamParams = TypedDict('HltbGameReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'sort': NotRequired[Literal['latest', 'score']],
    'page': NotRequired[int],
}, total=False)

HltbGameDefaultParams = TypedDict('HltbGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

HltbGameTextResponseParams = TypedDict('HltbGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

HltbGameStreamParams = TypedDict('HltbGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

HltbListsDefaultParams = TypedDict('HltbListsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['follows', 'updated', 'totalgames', 'totallength', 'name']],
}, total=False)

HltbListsTextResponseParams = TypedDict('HltbListsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['follows', 'updated', 'totalgames', 'totallength', 'name']],
}, total=False)

HltbListsStreamParams = TypedDict('HltbListsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['follows', 'updated', 'totalgames', 'totallength', 'name']],
}, total=False)

HltbPopularDefaultParams = TypedDict('HltbPopularDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HltbPopularTextResponseParams = TypedDict('HltbPopularTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HltbPopularStreamParams = TypedDict('HltbPopularStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HltbSearchDefaultParams = TypedDict('HltbSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[str],
    'range_category': NotRequired[str],
    'min_hours': NotRequired[int],
    'max_hours': NotRequired[int],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
    'modifier': NotRequired[str],
    'game_pass': NotRequired[bool],
}, total=False)

HltbSearchTextResponseParams = TypedDict('HltbSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[str],
    'range_category': NotRequired[str],
    'min_hours': NotRequired[int],
    'max_hours': NotRequired[int],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
    'modifier': NotRequired[str],
    'game_pass': NotRequired[bool],
}, total=False)

HltbSearchStreamParams = TypedDict('HltbSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[str],
    'range_category': NotRequired[str],
    'min_hours': NotRequired[int],
    'max_hours': NotRequired[int],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
    'modifier': NotRequired[str],
    'game_pass': NotRequired[bool],
}, total=False)

HltbStatsDefaultParams = TypedDict('HltbStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
}, total=False)

HltbStatsTextResponseParams = TypedDict('HltbStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
}, total=False)

HltbStatsStreamParams = TypedDict('HltbStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'genre': NotRequired[str],
    'genre_mode': NotRequired[str],
    'perspective': NotRequired[str],
    'perspective_mode': NotRequired[str],
    'flow': NotRequired[str],
    'flow_mode': NotRequired[str],
    'platform': NotRequired[str],
    'platform_mode': NotRequired[str],
    'year': NotRequired[str],
    'year_mode': NotRequired[str],
}, total=False)

HltbUserReviewsDefaultParams = TypedDict('HltbUserReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user': Required[str],
    'sort': NotRequired[Literal['latest', 'score', 'completion', 'alphabetical']],
    'page': NotRequired[int],
}, total=False)

HltbUserReviewsTextResponseParams = TypedDict('HltbUserReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user': Required[str],
    'sort': NotRequired[Literal['latest', 'score', 'completion', 'alphabetical']],
    'page': NotRequired[int],
}, total=False)

HltbUserReviewsStreamParams = TypedDict('HltbUserReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user': Required[str],
    'sort': NotRequired[Literal['latest', 'score', 'completion', 'alphabetical']],
    'page': NotRequired[int],
}, total=False)

HltbUserStatsDefaultParams = TypedDict('HltbUserStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HltbUserStatsTextResponseParams = TypedDict('HltbUserStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HltbUserStatsStreamParams = TypedDict('HltbUserStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HltbUsersDefaultParams = TypedDict('HltbUsersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['postcount', 'name', 'gender', 'numbacklog', 'numcomp']],
}, total=False)

HltbUsersTextResponseParams = TypedDict('HltbUsersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['postcount', 'name', 'gender', 'numbacklog', 'numcomp']],
}, total=False)

HltbUsersStreamParams = TypedDict('HltbUsersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['postcount', 'name', 'gender', 'numbacklog', 'numcomp']],
}, total=False)
