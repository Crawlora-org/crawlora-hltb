# HowLongToBeat clients for Crawlora

Official Crawlora client packages for the hosted HowLongToBeat API. Access 10 API endpoints covering game completion times, popular titles, search filters, user profiles, and statistics from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape HowLongToBeat locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by HowLongToBeat or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/hltb`](javascript/README.md)
- Python: [`crawlora-hltb`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-hltb`](go.mod)
- Ruby: [`crawlora-hltb`](ruby/README.md)
- Java: [`net.crawlora:crawlora-hltb:0.1.0`](java/README.md)
- PHP: [`crawlora/hltb`](php/README.md)
- Rust: [`crawlora-hltb`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public HowLongToBeat API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/hltb/filters` | `hltb-filters` | List HowLongToBeat's pinned search and statistics filter values |
| `GET` | `/hltb/game-reviews` | `hltb-game-reviews` | List a HowLongToBeat game's written reviews |
| `GET` | `/hltb/game/{id}` | `hltb-game` | Get one HowLongToBeat game's public catalog record and community time estimates |
| `GET` | `/hltb/lists` | `hltb-lists` | Search HowLongToBeat user lists |
| `GET` | `/hltb/popular` | `hltb-popular` | List HowLongToBeat's homepage popular-games feed |
| `GET` | `/hltb/search` | `hltb-search` | Search HowLongToBeat's public game catalogue |
| `GET` | `/hltb/stats` | `hltb-stats` | Read HowLongToBeat's public game statistics |
| `GET` | `/hltb/user-reviews` | `hltb-user-reviews` | List a HowLongToBeat user's written reviews |
| `GET` | `/hltb/user-stats` | `hltb-user-stats` | Read HowLongToBeat's community user statistics |
| `GET` | `/hltb/users` | `hltb-users` | Search HowLongToBeat users |

## License

MIT. See [LICENSE](LICENSE).
