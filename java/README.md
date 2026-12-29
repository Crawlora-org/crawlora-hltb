# Crawlora HowLongToBeat API client for Java

The official Java client for Crawlora's hosted HowLongToBeat API. It exposes 10 endpoints covering game completion times, popular titles, search filters, user profiles, and statistics. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-hltb</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-console) to get an API key.

```java
import net.crawlora.hltb.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.filters(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported HowLongToBeat API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-hltb/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-hltb)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-java-api-docs)
