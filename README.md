# Trulia Scraper API

Scrape Trulia with a JSON API. This repo has working Python examples for DataGuru's Trulia scraper APIs: Trulia Real Estate Agents, Trulia Real Estate Search and Trulia Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Trulia APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Trulia Real Estate Agents](#trulia-real-estate-agents) | Directory of local real estate agents on Trulia with ratings and past sales. | $0.0012 | [https://dataguru.cc/apis/trulia-agents/](https://dataguru.cc/apis/trulia-agents/) |
| [Trulia Real Estate Search](#trulia-real-estate-search) | Search homes for sale or rent on Trulia. | $0.0012 | [https://dataguru.cc/apis/trulia-search/](https://dataguru.cc/apis/trulia-search/) |
| [Trulia Property Details](#trulia-property-details) | Extract home details, price, beds, baths, local crime stats, schools, and neighborhood reviews from Trulia. | $0.0022 | [https://dataguru.cc/apis/trulia-property-details/](https://dataguru.cc/apis/trulia-property-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/trulia-scraper-api.git
cd trulia-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py trulia-agents
```

## Examples

Every example covers all 3 Trulia APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O trulia.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Trulia Real Estate Agents

Directory of local real estate agents on Trulia with ratings and past sales.

- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/agents`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/trulia-agents/
- Documentation: https://dataguru.cc/documentation/trulia-agents/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | City, State, or ZIP code, e.g. Austin, TX |

**Response fields:** `target`, `url`, `total_agents`, `agents`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trulia/agents" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "Austin, TX"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "target": "string",
  "url": "https://example.com/...",
  "total_agents": 0,
  "agents": [
    {
      "agent_name": "string",
      "broker_name": "string",
      "phone": "string",
      "listing_address": "string",
      "listing_price": "string",
      "listing_url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Trulia Real Estate Agents",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Trulia Real Estate Search

Search homes for sale or rent on Trulia.

- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/trulia-search/
- Documentation: https://dataguru.cc/documentation/trulia-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `listing_type` | string | no | Listing type: sale, rent Default: `sale`. |
| `query` | string | yes | City, State or ZIP, e.g. Austin, TX |

**Response fields:** `query`, `url`, `listing_type`, `total_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trulia/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Austin, TX"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "url": "https://example.com/...",
  "listing_type": "string",
  "total_results": 0,
  "results": [
    {
      "zpid": "1234567890",
      "url": "https://example.com/...",
      "title": "string",
      "address": {
        "street_address": "string",
        "city": "string",
        "state": "string",
        "zip_code": "string",
        "full_address": "string"
      },
      "price": "string",
      "price_value": 0.0,
      "currency": "USD",
      "price_per_square_foot": "string",
      "property_type": "string",
      "bedrooms": "string",
      "bathrooms": "string",
      "square_footage": "string",
      "lot_size": "string",
      "tags": [
        "string"
      ],
      "primary_photo": "https://example.com/...",
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Trulia Real Estate Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Trulia Property Details

Extract home details, price, beds, baths, local crime stats, schools, and neighborhood reviews from Trulia.

- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/trulia-property-details/
- Documentation: https://dataguru.cc/documentation/trulia-property-details/

The examples find the `target` with [Trulia Real Estate Search](#trulia-real-estate-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Trulia property URL or address slug |

**Response fields:** `url`, `title`, `description`, `primary_photo`, `zpid`, `price`, `zestimate`, `rent_zestimate`, `bedrooms`, `bathrooms`, `living_area_sqft`, `year_built`, `home_type`, `home_status`, `days_on_zillow`, `address`, `latitude`, `longitude`, `photos`, `price_history`, `tax_history`, `schools_and_neighborhood`, `schools`, `neighborhood`, `shopping_centers`, `hoa_fee`, `lot_size`, `heating`, `cooling`, `parking`, `agent`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trulia/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "url": "https://example.com/...",
  "title": "string",
  "description": "string",
  "primary_photo": "https://example.com/...",
  "zpid": "1234567890",
  "price": 0.0,
  "zestimate": 0.0,
  "rent_zestimate": 0.0,
  "bedrooms": 0.0,
  "bathrooms": 0.0,
  "living_area_sqft": 0.0,
  "year_built": 0.0,
  "home_type": "string",
  "home_status": "string",
  "days_on_zillow": 0.0,
  "address": {
    "street": "string",
    "city": "string",
    "state": "string",
    "zipcode": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "photos": [
    "https://example.com/..."
  ],
  "price_history": [
    "string"
  ],
  "tax_history": [
    "string"
  ],
  "schools_and_neighborhood": {
    "neighborhood": "string",
    "assigned_schools": [
      {
        "level": "string",
        "name": "string",
        "grades": "string",
        "distance_miles": 0.0,
        "greatschools_rating": 0.0
      }
    ],
    "shopping_centers": [
      {
        "name": "string",
        "distance": "string",
        "drive_time": "string"
      }
    ],
    "walk_score": 0.0,
    "transit_score": 0.0,
    "bike_score": 0.0,
    "flood_hazard_score": "string"
  },
  "schools": [
    "string"
  ],
  "neighborhood": "string",
  "shopping_centers": [
    "string"
  ],
  "hoa_fee": 0.0,
  "lot_size": "string",
  "heating": [
    "string"
  ],
  "cooling": [
    "string"
  ],
  "parking": [
    "string"
  ],
  "agent": {
    "name": "string",
    "phone": "string",
    "email": "user@example.com",
    "broker_name": "string",
    "broker_phone": "string",
    "mls_id": "1234567890",
    "mls_name": "string"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Trulia Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
