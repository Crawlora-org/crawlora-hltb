# @crawlora-org/hltb — HowLongToBeat API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted HowLongToBeat API.
It exposes 10 API endpoints for game completion times, popular titles, search filters, user profiles, and statistics through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-javascript-homepage). It does not run a browser or scrape HowLongToBeat locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by HowLongToBeat or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-javascript-pricing)

## Install

```sh
npm install @crawlora-org/hltb
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { HLTBClient } from "@crawlora-org/hltb";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new HLTBClient({ apiKey });
const result1 = await client.filters({});
console.log(result1);
const result2 = await client.search({ q: "zelda", size: 20 });
console.log(result2);
```

The client also exports `Client` as an alias for `HLTBClient`. Operation
methods are available directly in camelCase and through the `hltb`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-hltb/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-hltb/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported HowLongToBeat API endpoints

This package exposes each route below as a direct method and through the `hltb` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-hltb/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
