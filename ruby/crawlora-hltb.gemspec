require_relative "lib/crawlora/hltb/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-hltb"
  spec.version = Crawlora::Hltb::VERSION
  spec.summary = "HowLongToBeat API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted HowLongToBeat API. Access game completion times, popular titles, search filters, user profiles, and statistics. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltb-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-hltb", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-hltb/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
