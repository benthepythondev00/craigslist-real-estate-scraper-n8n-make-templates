# Craigslist Real Estate Scraper n8n & Make Workflow Templates (MIT)

This repository provides three ready-to-import n8n workflows and three matching Make.com scenario blueprints for [Craigslist Real Estate Scraper](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper) on RapidAPI. Each template calls `POST https://craigslist-real-estate-scraper.p.rapidapi.com/` with your `x-rapidapi-key` header and returns up to 10 structured Craigslist real estate listings per request (31 fields per row) without a headless browser, proxy pool, or Craigslist login.

- **API listing:** [Craigslist Real Estate Scraper on RapidAPI](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper)
- **Endpoint:** `POST https://craigslist-real-estate-scraper.p.rapidapi.com/`
- **Companion MCP server:** [benthepythondev00/craigslist-real-estate-scraper-mcp](https://github.com/benthepythondev00/craigslist-real-estate-scraper-mcp)
- **License:** MIT (`LICENSE`)
- **Last verified:** 2026-12-24 (live HTTP 201 response, 5 SF Bay 2BR rentals, 31 fields per listing)

## Included templates

| Template | n8n file | Make.com blueprint | What it automates |
|---|---|---|---|
| FSBO & Rental Lead Scorer | `workflows/n8n/craigslist-fsbo-lead-scorer.json` | `workflows/make/craigslist-fsbo-lead-scorer.blueprint.json` | Scheduled city search, filters out `possibleScam` rows, ranks leads by `lead_score` |
| Underpriced Rental Deal Alerts | `workflows/n8n/craigslist-underpriced-rental-alerts.json` | `workflows/make/craigslist-underpriced-rental-alerts.blueprint.json` | Daily scan for non-scam rentals priced at least 10% below neighborhood/city median (`priceVsMedianPct <= -10`) |
| Direct URL Status & Removal Monitor | `workflows/n8n/craigslist-url-status-monitor.json` | `workflows/make/craigslist-url-status-monitor.blueprint.json` | Polls tracked Craigslist URLs (`direct_urls` mode) and flags removed posts (`isDeleted`, `removedReason`) |

## How to import into n8n (3 steps)

1. Subscribe to the free BASIC plan (10 requests per month, up to 100 listings) on [RapidAPI](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper) and copy your `x-rapidapi-key`.
2. In n8n, set the `RAPIDAPI_KEY` environment variable (or replace `={{ $env.RAPIDAPI_KEY }}` in the HTTP Request node header with your RapidAPI credential).
3. Open a new workflow in n8n, select **Import from File**, and upload any JSON file from `workflows/n8n/`.

## How to import into Make.com (3 steps)

1. Open your Make.com dashboard and create a new Scenario.
2. Click the bottom toolbar menu (**...**), choose **Import Blueprint**, and upload any `.blueprint.json` file from `workflows/make/`.
3. Open module 1 (`HTTP - Make a request`) and replace `{{YOUR_RAPIDAPI_KEY}}` in the `x-rapidapi-key` header with your key from [RapidAPI](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper).

## Copy-paste code quickstarts

### cURL (`examples/curl_quickstart.sh`)

```bash
curl --request POST \
  --url "https://craigslist-real-estate-scraper.p.rapidapi.com/" \
  --header "Content-Type: application/json" \
  --header "x-rapidapi-host: craigslist-real-estate-scraper.p.rapidapi.com" \
  --header "x-rapidapi-key: YOUR_RAPIDAPI_KEY" \
  --data '{"mode":"search","city":"sfbay","category":"apa","minBedrooms":2,"minPrice":1800,"maxPrice":4500,"maxListings":5}'
```

### Node.js (`examples/search_listings.mjs`) and Python (`examples/search_listings.py`)

```bash
RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY node examples/search_listings.mjs sfbay apa 5
RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY python3 examples/search_listings.py sfbay apa 5
```

## Live sample response (verified 2026-12-24)

Full 5-listing JSON response is committed in `examples/live-sample-response.json`. First listing for `sfbay` 2-bedroom rentals (`minPrice: 1800`, `maxPrice: 4500`):

```json
{
  "post_id": "8007228309",
  "title": "$2,125 / 2br - 918ft bath in Pittsburg Area",
  "price": 2125,
  "bedrooms": 2,
  "bathrooms": 2,
  "sqft": 918,
  "neighborhood": "100 Leland Lane near Harbor ave",
  "by_owner": true,
  "lead_score": 78,
  "medianGroup": "sfbay | 2br",
  "medianGroupPrice": 2950,
  "medianSampleSize": 5,
  "priceVsMedianPct": -28,
  "possibleScam": false
}
```

## RapidAPI pricing and quotas

Prices verified on 2026-12-24 from [Craigslist Real Estate Scraper on RapidAPI](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper/pricing):

| Plan | Monthly price | Requests / month | Max listings / month (at 10/request) |
|---|---|---|---|
| BASIC | $0.00 | 10 | 100 |
| PRO | $24.99 | 124 | 1,240 |
| ULTRA | $49.00 | 25,000 | 250,000 |
| MEGA | $99.00 | 100,000 | 1,000,000 |

## Run offline validation tests

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The test suite validates every n8n workflow JSON, executes every n8n Code node in Node.js against `examples/live-sample-response.json`, validates every Make.com blueprint structure, and checks `schema.jsonld` and `llms.txt`.

## Frequently asked questions

### Do these workflows require a Craigslist account or headless browser?
No. All authentication is handled via your `x-rapidapi-key` header on RapidAPI. This repository is independent and not affiliated with Craigslist.

### Can I connect Google Sheets, Airtable, or Slack to the output?
Yes. Every n8n Code node and Make.com `SetVariables` module outputs flat fields (`post_id`, `title`, `price`, `bedrooms`, `bathrooms`, `sqft`, `neighborhood`, `by_owner`, `lead_score`, `price_vs_median_pct`, `reply_link`, `url`) ready to map into Google Sheets, Airtable, Notion, HubSpot, or Slack.

### Is there an MCP server for Claude, Cursor, or ChatGPT?
Yes. See the companion MIT-licensed MCP wrapper kit: [benthepythondev00/craigslist-real-estate-scraper-mcp](https://github.com/benthepythondev00/craigslist-real-estate-scraper-mcp).
