# HowLongToBeat API endpoint reference and client usage

This reference lists all 10 public HowLongToBeat API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/hltb`, `crawlora-hltb`, and `crawlora-hltb` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape HowLongToBeat locally; Crawlora is independent from and not endorsed by HowLongToBeat or its owners.

The package tracks the public API contract revision `sha256:6f8268205938de2112e0cca60518267391177b9633ae86b7d32f7e22c3b31bdc` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `hltb`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `filters` | `filters` | `hltb.filters` | `GET /hltb/filters` | — | List HowLongToBeat's pinned search and statistics filter values |
| `game` | `game` | `hltb.game` | `GET /hltb/game/{id}` | `id` (path, required) | Get one HowLongToBeat game's public catalog record and community time estimates |
| `gameReviews` | `game_reviews` | `hltb.game_reviews` | `GET /hltb/game-reviews` | `id` (query, required), `sort` (query, optional; values: `latest`, `score`), `page` (query, optional) | List a HowLongToBeat game's written reviews |
| `lists` | `lists` | `hltb.lists` | `GET /hltb/lists` | `q` (query, optional), `page` (query, optional), `size` (query, optional), `sort` (query, optional; values: `follows`, `updated`, `totalgames`, `totallength`, `name`) | Search HowLongToBeat user lists |
| `popular` | `popular` | `hltb.popular` | `GET /hltb/popular` | — | List HowLongToBeat's homepage popular-games feed |
| `search` | `search` | `hltb.search` | `GET /hltb/search` | `q` (query, optional), `page` (query, optional), `size` (query, optional), `sort` (query, optional), `range_category` (query, optional), `min_hours` (query, optional), `max_hours` (query, optional), `platform` (query, optional), `platform_mode` (query, optional), `genre` (query, optional), `genre_mode` (query, optional), `perspective` (query, optional), `perspective_mode` (query, optional), `flow` (query, optional), `flow_mode` (query, optional), `year` (query, optional), `year_mode` (query, optional), `modifier` (query, optional), `game_pass` (query, optional) | Search HowLongToBeat's public game catalogue |
| `stats` | `stats` | `hltb.stats` | `GET /hltb/stats` | `genre` (query, optional), `genre_mode` (query, optional), `perspective` (query, optional), `perspective_mode` (query, optional), `flow` (query, optional), `flow_mode` (query, optional), `platform` (query, optional), `platform_mode` (query, optional), `year` (query, optional), `year_mode` (query, optional) | Read HowLongToBeat's public game statistics |
| `userReviews` | `user_reviews` | `hltb.user_reviews` | `GET /hltb/user-reviews` | `user` (query, required), `sort` (query, optional; values: `latest`, `score`, `completion`, `alphabetical`), `page` (query, optional) | List a HowLongToBeat user's written reviews |
| `users` | `users` | `hltb.users` | `GET /hltb/users` | `q` (query, optional), `page` (query, optional), `size` (query, optional), `sort` (query, optional; values: `postcount`, `name`, `gender`, `numbacklog`, `numcomp`) | Search HowLongToBeat users |
| `userStats` | `user_stats` | `hltb.user_stats` | `GET /hltb/user-stats` | — | Read HowLongToBeat's community user statistics |

## Client forms

- JavaScript: import `HLTBClient` (also exported as `Client`) from `@crawlora-org/hltb`; use `new HLTBClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `HLTBClient` (also exported as `Client`) from `crawlora_hltb`; use `with HLTBClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncHLTBClient`, used with `async with` and `await`.
- Rust: add `crawlora-hltb` with Cargo; import `Client` and the generated operation parameter struct, then call `client.hltb.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-hltb/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
