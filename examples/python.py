import os

from crawlora_hltb import HLTBClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with HLTBClient(api_key=api_key) as client:
    filters = client.filters()
    print('filters', filters)
    search = client.search(q='zelda', size=20)
    print('search', search)
