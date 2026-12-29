# Crawlora HowLongToBeat API client for Ruby (`crawlora-hltb`)

This Ruby gem calls Crawlora's hosted HowLongToBeat API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering game completion times, popular titles, search filters, user profiles, and statistics; it does not call or scrape HowLongToBeat directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-pricing)

## Install

```ruby
gem "crawlora-hltb"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/hltb"

client = Crawlora::Hltb::Client.new
result = client.request("hltb-filters", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Hltb::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported HowLongToBeat API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-hltb/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-hltb) for account setup, the API operation reference, and release history.
