require "json"
require "net/http"
require "uri"

module Crawlora
  module Hltb
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"hltb-filters": {"bodyParam": null, "bodyRequired": false, "id": "hltb-filters", "method": "GET", "params": [], "path": "/hltb/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-game": {"bodyParam": null, "bodyRequired": false, "id": "hltb-game", "method": "GET", "params": [{"description": "HowLongToBeat game id, as returned by hltb_popular or taken from a HowLongToBeat /game/{id} URL", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 2127}], "path": "/hltb/game/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-game-reviews": {"bodyParam": null, "bodyRequired": false, "id": "hltb-game-reviews", "method": "GET", "params": [{"description": "HowLongToBeat game id, from hltb_search or hltb_popular", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2127}, {"default": "latest", "description": "Review order", "enum": ["latest", "score"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page of 50 reviews", "in": "query", "name": "page", "type": "integer"}], "path": "/hltb/game-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["latest", "score"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltb-lists": {"bodyParam": null, "bodyRequired": false, "id": "hltb-lists", "method": "GET", "params": [{"description": "Free-text list search terms; empty returns the site's browse of all lists", "in": "query", "name": "q", "type": "string"}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer"}, {"default": 20, "description": "Results per page, 1-25", "in": "query", "name": "size", "type": "integer"}, {"default": "follows", "description": "Sort order", "enum": ["follows", "updated", "totalgames", "totallength", "name"], "in": "query", "name": "sort", "type": "string"}], "path": "/hltb/lists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"enum": ["follows", "updated", "totalgames", "totallength", "name"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltb-popular": {"bodyParam": null, "bodyRequired": false, "id": "hltb-popular", "method": "GET", "params": [], "path": "/hltb/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-search": {"bodyParam": null, "bodyRequired": false, "id": "hltb-search", "method": "GET", "params": [{"description": "Free-text game search terms; empty returns the site's catalogue browse", "in": "query", "name": "q", "type": "string"}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer"}, {"default": 20, "description": "Results per page, 1-25", "in": "query", "name": "size", "type": "integer"}, {"default": "popular", "description": "Sort category from hltb_filters sort_categories", "in": "query", "name": "sort", "type": "string"}, {"default": "main", "description": "Length range category from hltb_filters range_categories", "in": "query", "name": "range_category", "type": "string"}, {"description": "Optional minimum length in whole hours", "in": "query", "name": "min_hours", "type": "integer"}, {"description": "Optional maximum length in whole hours", "in": "query", "name": "max_hours", "type": "integer"}, {"description": "Comma-separated platform values from hltb_filters platforms", "in": "query", "name": "platform", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "platform_mode", "type": "string"}, {"description": "Comma-separated genre values from hltb_filters genres", "in": "query", "name": "genre", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "genre_mode", "type": "string"}, {"description": "Comma-separated perspective values from hltb_filters perspectives", "in": "query", "name": "perspective", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "perspective_mode", "type": "string"}, {"description": "Comma-separated flow values from hltb_filters flows", "in": "query", "name": "flow", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "flow_mode", "type": "string"}, {"description": "Comma-separated release years from hltb_filters years", "in": "query", "name": "year", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "year_mode", "type": "string"}, {"description": "Modifier from hltb_filters modifiers", "in": "query", "name": "modifier", "type": "string"}, {"description": "Apply the site's Game Pass toggle", "in": "query", "name": "game_pass", "type": "boolean"}], "path": "/hltb/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "range_category", "type": "string"}, {"in": "query", "name": "min_hours", "type": "integer"}, {"in": "query", "name": "max_hours", "type": "integer"}, {"in": "query", "name": "platform", "type": "string"}, {"in": "query", "name": "platform_mode", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "genre_mode", "type": "string"}, {"in": "query", "name": "perspective", "type": "string"}, {"in": "query", "name": "perspective_mode", "type": "string"}, {"in": "query", "name": "flow", "type": "string"}, {"in": "query", "name": "flow_mode", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "year_mode", "type": "string"}, {"in": "query", "name": "modifier", "type": "string"}, {"in": "query", "name": "game_pass", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "hltb-stats": {"bodyParam": null, "bodyRequired": false, "id": "hltb-stats", "method": "GET", "params": [{"description": "Comma-separated genre values from hltb_filters genres", "in": "query", "name": "genre", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "genre_mode", "type": "string"}, {"description": "Comma-separated perspective values from hltb_filters perspectives", "in": "query", "name": "perspective", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "perspective_mode", "type": "string"}, {"description": "Comma-separated flow values from hltb_filters flows", "in": "query", "name": "flow", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "flow_mode", "type": "string"}, {"description": "Comma-separated platform values from hltb_filters platforms", "in": "query", "name": "platform", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "platform_mode", "type": "string"}, {"description": "Comma-separated release years from hltb_filters years", "in": "query", "name": "year", "type": "string"}, {"default": "include", "description": "include or exclude", "in": "query", "name": "year_mode", "type": "string"}], "path": "/hltb/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "genre_mode", "type": "string"}, {"in": "query", "name": "perspective", "type": "string"}, {"in": "query", "name": "perspective_mode", "type": "string"}, {"in": "query", "name": "flow", "type": "string"}, {"in": "query", "name": "flow_mode", "type": "string"}, {"in": "query", "name": "platform", "type": "string"}, {"in": "query", "name": "platform_mode", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "year_mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltb-user-reviews": {"bodyParam": null, "bodyRequired": false, "id": "hltb-user-reviews", "method": "GET", "params": [{"description": "HowLongToBeat user name, from hltb_users", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "tiamat911"}, {"default": "latest", "description": "Review order", "enum": ["latest", "score", "completion", "alphabetical"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page of 50 reviews", "in": "query", "name": "page", "type": "integer"}], "path": "/hltb/user-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}, {"enum": ["latest", "score", "completion", "alphabetical"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltb-user-stats": {"bodyParam": null, "bodyRequired": false, "id": "hltb-user-stats", "method": "GET", "params": [], "path": "/hltb/user-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltb-users": {"bodyParam": null, "bodyRequired": false, "id": "hltb-users", "method": "GET", "params": [{"description": "Free-text user name search terms; empty returns the site's browse of all users", "in": "query", "name": "q", "type": "string"}, {"default": 1, "description": "1-based result page", "in": "query", "name": "page", "type": "integer"}, {"default": 20, "description": "Results per page, 1-25", "in": "query", "name": "size", "type": "integer"}, {"default": "postcount", "description": "Sort order", "enum": ["postcount", "name", "gender", "numbacklog", "numcomp"], "in": "query", "name": "sort", "type": "string"}], "path": "/hltb/users", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"enum": ["postcount", "name", "gender", "numbacklog", "numcomp"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["hltb-filters", "hltb-game", "hltb-game-reviews", "hltb-lists", "hltb-popular", "hltb-search", "hltb-stats", "hltb-user-reviews", "hltb-user-stats", "hltb-users"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-hltb-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-filters', params, response_type: response_type)
      end
      define_method('game_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-game-reviews', params, response_type: response_type)
      end
      define_method('game') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-game', params, response_type: response_type)
      end
      define_method('lists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-lists', params, response_type: response_type)
      end
      define_method('popular') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-popular', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-search', params, response_type: response_type)
      end
      define_method('stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-stats', params, response_type: response_type)
      end
      define_method('user_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-user-reviews', params, response_type: response_type)
      end
      define_method('user_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-user-stats', params, response_type: response_type)
      end
      define_method('users') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltb-users', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
