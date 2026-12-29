# Crawlora HowLongToBeat API client for PHP (`crawlora/hltb`)

This PHP package calls Crawlora's hosted HowLongToBeat API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering game completion times, popular titles, search filters, user profiles, and statistics. It does not call or scrape HowLongToBeat directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-pricing)

## Install

```sh
composer require crawlora/hltb
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Hltb\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("hltb-filters", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported HowLongToBeat API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-hltb/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-hltb). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-hltb/blob/main/docs/usage.md).
