import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class HLTBClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-hltb-js/0.1.0" });
    this["filters"] = (...args) => this.request("hltb-filters", ...args);
    this["gameReviews"] = (...args) => this.request("hltb-game-reviews", ...args);
    this["game"] = (...args) => this.request("hltb-game", ...args);
    this["lists"] = (...args) => this.request("hltb-lists", ...args);
    this["popular"] = (...args) => this.request("hltb-popular", ...args);
    this["search"] = (...args) => this.request("hltb-search", ...args);
    this["stats"] = (...args) => this.request("hltb-stats", ...args);
    this["userReviews"] = (...args) => this.request("hltb-user-reviews", ...args);
    this["userStats"] = (...args) => this.request("hltb-user-stats", ...args);
    this["users"] = (...args) => this.request("hltb-users", ...args);
  }
}

export { HLTBClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default HLTBClient;
