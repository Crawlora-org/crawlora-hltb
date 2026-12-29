# Crawlora HowLongToBeat Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hltb | `hltb.filters` | `hltb-filters` | `GET /hltb/filters` | none | `ApiKeyAuth` | `HltbFiltersResponse` |  |
| hltb | `hltb.game_reviews` | `hltb-game-reviews` | `GET /hltb/game-reviews` | `id` (query i64 required)<br>`sort` (query String enum{latest, score})<br>`page` (query i64) | `ApiKeyAuth` | `HltbGameReviewsResponse` |  |
| hltb | `hltb.game` | `hltb-game` | `GET /hltb/game/{id}` | `id` (path i64 required) | `ApiKeyAuth` | `HltbGameResponse` |  |
| hltb | `hltb.lists` | `hltb-lists` | `GET /hltb/lists` | `q` (query String)<br>`page` (query i64)<br>`size` (query i64)<br>`sort` (query String enum{follows, updated, totalgames, totallength, name}) | `ApiKeyAuth` | `HltbListsResponse` |  |
| hltb | `hltb.popular` | `hltb-popular` | `GET /hltb/popular` | none | `ApiKeyAuth` | `HltbPopularResponse` |  |
| hltb | `hltb.search` | `hltb-search` | `GET /hltb/search` | `q` (query String)<br>`page` (query i64)<br>`size` (query i64)<br>`sort` (query String)<br>`range_category` (query String)<br>`min_hours` (query i64)<br>`max_hours` (query i64)<br>`platform` (query String)<br>`platform_mode` (query String)<br>`genre` (query String)<br>`genre_mode` (query String)<br>`perspective` (query String)<br>`perspective_mode` (query String)<br>`flow` (query String)<br>`flow_mode` (query String)<br>`year` (query String)<br>`year_mode` (query String)<br>`modifier` (query String)<br>`game_pass` (query bool) | `ApiKeyAuth` | `HltbSearchResponse` |  |
| hltb | `hltb.stats` | `hltb-stats` | `GET /hltb/stats` | `genre` (query String)<br>`genre_mode` (query String)<br>`perspective` (query String)<br>`perspective_mode` (query String)<br>`flow` (query String)<br>`flow_mode` (query String)<br>`platform` (query String)<br>`platform_mode` (query String)<br>`year` (query String)<br>`year_mode` (query String) | `ApiKeyAuth` | `HltbStatsResponse` |  |
| hltb | `hltb.user_reviews` | `hltb-user-reviews` | `GET /hltb/user-reviews` | `user` (query String required)<br>`sort` (query String enum{latest, score, completion, alphabetical})<br>`page` (query i64) | `ApiKeyAuth` | `HltbUserReviewsResponse` |  |
| hltb | `hltb.user_stats` | `hltb-user-stats` | `GET /hltb/user-stats` | none | `ApiKeyAuth` | `HltbUserStatsResponse` |  |
| hltb | `hltb.users` | `hltb-users` | `GET /hltb/users` | `q` (query String)<br>`page` (query i64)<br>`size` (query i64)<br>`sort` (query String enum{postcount, name, gender, numbacklog, numcomp}) | `ApiKeyAuth` | `HltbUsersResponse` |  |
