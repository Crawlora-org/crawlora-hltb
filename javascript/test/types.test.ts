import { HLTBClient } from "../src/index.js";

const client = new HLTBClient({ apiKey: "test-key" });
void client.gameReviews({"id": 1});
void client.request("hltb-game-reviews", {"id": 1});
const streamResponse: Promise<Response> = client.request("hltb-game-reviews", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("hltb-game-reviews", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.gameReviews({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("hltb-game-reviews", {"id": 1, "sort": "latest", "page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("hltb-game-reviews", {"id": 1}, { responseType: "text" });
void rawText;


void client.filters();
void client.request("hltb-filters");
// @ts-expect-error The selected operation requires its documented params.
void client.gameReviews();
