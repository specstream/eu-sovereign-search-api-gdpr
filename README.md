# EU egress web search API for GDPR work

A starter for European AI apps that search the live web through [SpecStream](https://specstream.ai/?src=gh-eu) with the controls a GDPR review asks about. Each one is a setting on the API key or a header on the call:

| Control | How |
|---|---|
| Searches leave only from Frankfurt, Germany | `"eu_egress_only": true` on the key. Every search with it, on `/v1/web-search` and on every drop-in route, reaches each search engine and page directly from SpecStream's servers in Frankfurt. |
| No request text or answer kept | `"zero_retention": true` on the key. Nothing is kept after the reply; the log keeps only time, endpoint, key, status, latency and price. |
| Your end users stay pseudonymous | `X-End-User-Id` on each call. SpecStream keeps only the label's SHA-256 hash and sums usage by it. |
| A spending cap per end user | `X-End-User-Cap-Cents` on each call caps that user's spend in the current UTC month. |
| A record of every call | `GET /v1/account/requests` and `GET /v1/account/usage?group=end_user`, as JSON or CSV |
| A data processing agreement | [specstream.ai/dpa](https://specstream.ai/dpa) |

Search runs on the fast tier: $1 per 1,000 searches, 937 ms median over 6,548 live calls in the 7 days to December 1, 2026. Pages read through the Extract API cost $0.80 per 1,000.

## Run it

Get a key under Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace). New accounts get $2 of credit with no card: 2,000 fast searches.

```bash
pip install -r requirements.txt

# 1. Turn both settings on, for a new key or one you have
export SPECSTREAM_MANAGE_TOKEN=...          # the account owner's session token or a management key
python python/eu_key.py create "eu production"
python python/eu_key.py set <key id>
python python/eu_key.py list

# 2. Search with that key, labeled and capped per end user
export SPECSTREAM_API_KEY=your_eu_key
python python/eu_search.py "Bundesnetzagentur Entscheidung Rechenzentren 2026" user-4711
npx tsx typescript/euSearch.ts "Bundesnetzagentur Entscheidung Rechenzentren 2026" user-4711

# 3. Usage by end user, day or key
python python/usage_by_user.py end_user
python python/usage_by_user.py day --csv > usage.csv
```

The same settings with curl:

```bash
curl -X PATCH https://api.specstream.ai/v1/account/keys/<key id> \
  -H "Authorization: Bearer $SPECSTREAM_MANAGE_TOKEN" -H "Content-Type: application/json" \
  -d '{"eu_egress_only": true, "zero_retention": true}'
```

## Keep your current client

An EU egress key works on every drop-in route, so a client written for another search API keeps its code. Change the base URL and the key: Brave Search at `https://api.specstream.ai` (`GET /res/v1/web/search`), Tavily at `https://api.specstream.ai/tavily`, Exa at `https://api.specstream.ai/exa`, SerpApi at `https://api.specstream.ai/serpapi`. Every route is listed in [tavily-exa-firecrawl-dropin](https://github.com/specstream/tavily-exa-firecrawl-dropin).

## More

* Sanctions, sub-processor and vendor risk data for compliance teams: [specstream.ai/for/compliance](https://specstream.ai/for/compliance)
* Security and account controls: [specstream.ai/security](https://specstream.ai/security)
* Side by side: [vs Brave Search API](https://specstream.ai/vs/brave-search-api), [vs Cognism](https://specstream.ai/vs/cognism)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## EU compliance: DORA, NIS2 and the EU AI Act

* NIS2 supplier monitoring: [specstream.ai/nis2-vendor-monitoring](https://specstream.ai/nis2-vendor-monitoring)
* EU AI Act vendor inventory: [specstream.ai/eu-ai-act-vendor-inventory](https://specstream.ai/eu-ai-act-vendor-inventory)
* DORA Register of Information API, $0.05 a lookup: [specstream.ai/dora-api](https://specstream.ai/dora-api)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Scores and method on public benchmarks: [specstream.ai/benchmarks](https://specstream.ai/benchmarks)
* Live web search and page text inside Clay tables: [specstream.ai/integrations/clay](https://specstream.ai/integrations/clay)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
