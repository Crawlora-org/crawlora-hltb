# Crawlora HowLongToBeat JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hltb | `hltb.filters` | `hltb-filters` | `GET /hltb/filters` | none | `ApiKeyAuth` | `HltbFiltersResponse` |  |
| hltb | `hltb.gameReviews` | `hltb-game-reviews` | `GET /hltb/game-reviews` | `id` (query number required)<br>`sort` (query "latest" \| "score")<br>`page` (query number) | `ApiKeyAuth` | `HltbGameReviewsResponse` |  |
| hltb | `hltb.game` | `hltb-game` | `GET /hltb/game/{id}` | `id` (path number required) | `ApiKeyAuth` | `HltbGameResponse` |  |
| hltb | `hltb.lists` | `hltb-lists` | `GET /hltb/lists` | `q` (query string)<br>`page` (query number)<br>`size` (query number)<br>`sort` (query "follows" \| "updated" \| "totalgames" \| "totallength" \| "name") | `ApiKeyAuth` | `HltbListsResponse` |  |
| hltb | `hltb.popular` | `hltb-popular` | `GET /hltb/popular` | none | `ApiKeyAuth` | `HltbPopularResponse` |  |
| hltb | `hltb.search` | `hltb-search` | `GET /hltb/search` | `q` (query string)<br>`page` (query number)<br>`size` (query number)<br>`sort` (query string)<br>`range_category` (query string)<br>`min_hours` (query number)<br>`max_hours` (query number)<br>`platform` (query string)<br>`platform_mode` (query string)<br>`genre` (query string)<br>`genre_mode` (query string)<br>`perspective` (query string)<br>`perspective_mode` (query string)<br>`flow` (query string)<br>`flow_mode` (query string)<br>`year` (query string)<br>`year_mode` (query string)<br>`modifier` (query string)<br>`game_pass` (query boolean) | `ApiKeyAuth` | `HltbSearchResponse` |  |
| hltb | `hltb.stats` | `hltb-stats` | `GET /hltb/stats` | `genre` (query string)<br>`genre_mode` (query string)<br>`perspective` (query string)<br>`perspective_mode` (query string)<br>`flow` (query string)<br>`flow_mode` (query string)<br>`platform` (query string)<br>`platform_mode` (query string)<br>`year` (query string)<br>`year_mode` (query string) | `ApiKeyAuth` | `HltbStatsResponse` |  |
| hltb | `hltb.userReviews` | `hltb-user-reviews` | `GET /hltb/user-reviews` | `user` (query string required)<br>`sort` (query "latest" \| "score" \| "completion" \| "alphabetical")<br>`page` (query number) | `ApiKeyAuth` | `HltbUserReviewsResponse` |  |
| hltb | `hltb.userStats` | `hltb-user-stats` | `GET /hltb/user-stats` | none | `ApiKeyAuth` | `HltbUserStatsResponse` |  |
| hltb | `hltb.users` | `hltb-users` | `GET /hltb/users` | `q` (query string)<br>`page` (query number)<br>`size` (query number)<br>`sort` (query "postcount" \| "name" \| "gender" \| "numbacklog" \| "numcomp") | `ApiKeyAuth` | `HltbUsersResponse` |  |
