<?php

declare(strict_types=1);

namespace Crawlora\Hltb;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'hltb';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["hltb-filters", "hltb-game", "hltb-game-reviews", "hltb-lists", "hltb-popular", "hltb-search", "hltb-stats", "hltb-user-reviews", "hltb-user-stats", "hltb-users"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"hltb-filters": {"bodyParam": null, "bodyRequired": false, "id": "hltb-filters", "method": "GET", "params": [], "path": "/hltb/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-game": {"bodyParam": null, "bodyRequired": false, "id": "hltb-game", "method": "GET", "params": [{"description": "HowLongToBeat game id, as returned by hltb_popular or taken from a HowLongToBeat /game/{id} URL", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 2127}], "path": "/hltb/game/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-game-reviews": {"bodyParam": null, "bodyRequired": false, "id": "hltb-game-reviews", "method": "GET", "params": [{"description": "HowLongToBeat game id, from hltb_search or hltb_popular", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2127}, {"default": "latest", "description": "Review order", "enum": ["latest", "score"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page of 50 reviews", "in": "query", "name": "page", "type": "integer"}], "path": "/hltb/game-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["latest", "score"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltb-lists": {"bodyParam": null, "bodyRequired": false, "id": "hltb-lists", "method": "GET", "params": [{"description": "Free-text list search terms; empty returns the site's browse of all lists", "in": "query", "name": "q", "type": "string"}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer"}, {"default": 20, "description": "Results per page, 1-25", "in": "query", "name": "size", "type": "integer"}, {"default": "follows", "description": "Sort order", "enum": ["follows", "updated", "totalgames", "totallength", "name"], "in": "query", "name": "sort", "type": "string"}], "path": "/hltb/lists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"enum": ["follows", "updated", "totalgames", "totallength", "name"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltb-popular": {"bodyParam": null, "bodyRequired": false, "id": "hltb-popular", "method": "GET", "params": [], "path": "/hltb/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-search": {"bodyParam": null, "bodyRequired": false, "id": "hltb-search", "method": "GET", "params": [{"description": "Free-text game search terms; empty returns the site's catalogue browse", "in": "query", "name": "q", "type": "string"}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer"}, {"default": 20, "description": "Results per page, 1-25", "in": "query", "name": "size", "type": "integer"}, {"default": "popular", "description": "Sort category from hltb_filters sort_categories", "in": "query", "name": "sort", "type": "string"}, {"default": "main", "description": "Length range category from hltb_filters range_categories", "in": "query", "name": "range_category", "type": "string"}, {"description": "Optional minimum length in whole hours", "in": "query", "name": "min_hours", "type": "integer"}, {"description": "Optional maximum length in whole hours", "in": "query", "name": "max_hours", "type": "integer"}, {"description": "Comma-separated platform values from hltb_filters platforms", "in": "query", "name": "platform", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "platform_mode", "type": "string"}, {"description": "Comma-separated genre values from hltb_filters genres", "in": "query", "name": "genre", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "genre_mode", "type": "string"}, {"description": "Comma-separated perspective values from hltb_filters perspectives", "in": "query", "name": "perspective", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "perspective_mode", "type": "string"}, {"description": "Comma-separated flow values from hltb_filters flows", "in": "query", "name": "flow", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "flow_mode", "type": "string"}, {"description": "Comma-separated release years from hltb_filters years", "in": "query", "name": "year", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "year_mode", "type": "string"}, {"description": "Modifier from hltb_filters modifiers", "in": "query", "name": "modifier", "type": "string"}, {"description": "Apply the site's Game Pass toggle", "in": "query", "name": "game_pass", "type": "boolean"}], "path": "/hltb/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "range_category", "type": "string"}, {"in": "query", "name": "min_hours", "type": "integer"}, {"in": "query", "name": "max_hours", "type": "integer"}, {"in": "query", "name": "platform", "type": "string"}, {"in": "query", "name": "platform_mode", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "genre_mode", "type": "string"}, {"in": "query", "name": "perspective", "type": "string"}, {"in": "query", "name": "perspective_mode", "type": "string"}, {"in": "query", "name": "flow", "type": "string"}, {"in": "query", "name": "flow_mode", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "year_mode", "type": "string"}, {"in": "query", "name": "modifier", "type": "string"}, {"in": "query", "name": "game_pass", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "hltb-stats": {"bodyParam": null, "bodyRequired": false, "id": "hltb-stats", "method": "GET", "params": [{"description": "Comma-separated genre values from hltb_filters genres", "in": "query", "name": "genre", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "genre_mode", "type": "string"}, {"description": "Comma-separated perspective values from hltb_filters perspectives", "in": "query", "name": "perspective", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "perspective_mode", "type": "string"}, {"description": "Comma-separated flow values from hltb_filters flows", "in": "query", "name": "flow", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "flow_mode", "type": "string"}, {"description": "Comma-separated platform values from hltb_filters platforms", "in": "query", "name": "platform", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "platform_mode", "type": "string"}, {"description": "Comma-separated release years from hltb_filters years", "in": "query", "name": "year", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "year_mode", "type": "string"}], "path": "/hltb/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "genre_mode", "type": "string"}, {"in": "query", "name": "perspective", "type": "string"}, {"in": "query", "name": "perspective_mode", "type": "string"}, {"in": "query", "name": "flow", "type": "string"}, {"in": "query", "name": "flow_mode", "type": "string"}, {"in": "query", "name": "platform", "type": "string"}, {"in": "query", "name": "platform_mode", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "year_mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltb-user-reviews": {"bodyParam": null, "bodyRequired": false, "id": "hltb-user-reviews", "method": "GET", "params": [{"description": "HowLongToBeat user name, from hltb_users", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "tiamat911"}, {"default": "latest", "description": "Review order", "enum": ["latest", "score", "completion", "alphabetical"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page of 50 reviews", "in": "query", "name": "page", "type": "integer"}], "path": "/hltb/user-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}, {"enum": ["latest", "score", "completion", "alphabetical"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltb-user-stats": {"bodyParam": null, "bodyRequired": false, "id": "hltb-user-stats", "method": "GET", "params": [], "path": "/hltb/user-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-users": {"bodyParam": null, "bodyRequired": false, "id": "hltb-users", "method": "GET", "params": [{"description": "Free-text user name search terms; empty returns the site's browse of all users", "in": "query", "name": "q", "type": "string"}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer"}, {"default": 20, "description": "Results per page, 1-25", "in": "query", "name": "size", "type": "integer"}, {"default": "postcount", "description": "Sort order", "enum": ["postcount", "name", "gender", "numbacklog", "numcomp"], "in": "query", "name": "sort", "type": "string"}], "path": "/hltb/users", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"enum": ["postcount", "name", "gender", "numbacklog", "numcomp"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-hltb-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-filters", $params, $responseType);
    }
    public function game_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-game-reviews", $params, $responseType);
    }
    public function game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-game", $params, $responseType);
    }
    public function lists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-lists", $params, $responseType);
    }
    public function popular(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-popular", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-search", $params, $responseType);
    }
    public function stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-stats", $params, $responseType);
    }
    public function user_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-user-reviews", $params, $responseType);
    }
    public function user_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-user-stats", $params, $responseType);
    }
    public function users(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltb-users", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
