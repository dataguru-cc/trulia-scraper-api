# Trulia Scraper API

Scrape Trulia with a JSON API. This repo has working Python examples for DataGuru's Trulia scraper APIs: Trulia Real Estate Agents, Trulia Real Estate Search and Trulia Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Trulia APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Trulia Real Estate Agents](#trulia-real-estate-agents) | Directory of local real estate agents on Trulia with ratings and past sales. | $0.0008 | [https://dataguru.cc/apis/trulia-agents/](https://dataguru.cc/apis/trulia-agents/) |
| [Trulia Real Estate Search](#trulia-real-estate-search) | Search homes for sale or rent on Trulia. | $0.0008 | [https://dataguru.cc/apis/trulia-search/](https://dataguru.cc/apis/trulia-search/) |
| [Trulia Property Details](#trulia-property-details) | Extract home details, price, beds, baths, local crime stats, schools, and neighborhood reviews from Trulia. | $0.0008 | [https://dataguru.cc/apis/trulia-property-details/](https://dataguru.cc/apis/trulia-property-details/) |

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
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "target": "Austin, TX",
  "url": "https://www.trulia.com/for_sale/Austin,TX/",
  "total_agents": 3,
  "agents": [
    {
      "agent_name": "Nicholas Bludau",
      "broker_name": "Austin Marketing + Development",
      "phone": "+1 555-0100",
      "listing_address": "2016 Dinsdale Ln",
      "listing_price": "$389,000",
      "listing_url": "https://www.trulia.com/home/2016-dinsdale-ln-austin-tx-78741-145654947"
    },
    {
      "agent_name": "Gary DePinto",
      "broker_name": "Metro 512 Realty",
      "phone": "+1 555-0100",
      "listing_address": "10204A Oak Grove Cir",
      "listing_price": "$599,999",
      "listing_url": "https://www.trulia.com/home/10204a-oak-grove-cir-austin-tx-78736-467093038"
    },
    {
      "agent_name": "Darsh Parikh",
      "broker_name": "Compass RE Texas, LLC",
      "phone": "+1 555-0100",
      "listing_address": "1414 Karen Ave #2",
      "listing_price": "$1,300,000",
      "listing_url": "https://www.trulia.com/home/1414-karen-ave-2-austin-tx-78757-467092745"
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
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "Austin, TX",
  "url": "https://www.trulia.com/for_sale/Austin,TX/",
  "listing_type": "sale",
  "total_results": 40,
  "results": [
    {
      "zpid": "67391713",
      "url": "https://www.trulia.com/home/10221-signal-hill-rd-austin-tx-78737-67391713",
      "title": "10221 Signal Hill Rd, Austin, TX 78737",
      "address": {
        "street_address": "10221 Signal Hill Rd",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78737",
        "full_address": "10221 Signal Hill Rd, Austin, TX 78737"
      },
      "price": "$559,000",
      "price_value": 559000,
      "currency": "USD",
      "price_per_square_foot": "$417/sqft",
      "property_type": "SINGLE_FAMILY_HOME",
      "bedrooms": 3,
      "bathrooms": 2,
      "square_footage": "1,338 sqft",
      "lot_size": "1.09 acres",
      "tags": [
        "NEW - 17 HRS AGO",
        "FORECLOSURE",
        "BANK OWNED",
        "3D VIEW",
        "1.09 ACRES"
      ],
      "primary_photo": {
        "small": "https://www.trulia.com/pictures/thumbs_3/zillowstatic/fp/81e8d7bc5fc826334392061f02a05749-full.jpg",
        "medium": "https://www.trulia.com/pictures/thumbs_4/zillowstatic/fp/81e8d7bc5fc826334392061f02a05749-full.jpg",
        "__typename": "MEDIA_ImageResource",
        "large": "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/81e8d7bc5fc826334392061f02a05749-full.jpg"
      },
      "coordinates": {
        "latitude": 30.18455,
        "longitude": -97.96045
      }
    },
    {
      "zpid": "29346905",
      "url": "https://www.trulia.com/home/1704-carlotta-ln-austin-tx-78733-29346905",
      "title": "1704 Carlotta Ln, Austin, TX 78733",
      "address": {
        "street_address": "1704 Carlotta Ln",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78733",
        "full_address": "1704 Carlotta Ln, Austin, TX 78733"
      },
      "price": "$1,046,000",
      "price_value": 1046000,
      "currency": "USD",
      "price_per_square_foot": "$396/sqft",
      "property_type": "SINGLE_FAMILY_HOME",
      "bedrooms": "Studio",
      "bathrooms": 3,
      "square_footage": "2,636 sqft",
      "lot_size": "1.06 acres",
      "tags": [
        "NEW - 21 HRS AGO",
        "AUCTION",
        "1.06 ACRES"
      ],
      "primary_photo": {
        "small": "https://www.trulia.com/pictures/thumbs_3/zillowstatic/fp/a85768f42c4e068cb9b8a2e3d10e30d7-full.jpg",
        "medium": "https://www.trulia.com/pictures/thumbs_4/zillowstatic/fp/a85768f42c4e068cb9b8a2e3d10e30d7-full.jpg",
        "__typename": "MEDIA_ImageResource",
        "large": "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/a85768f42c4e068cb9b8a2e3d10e30d7-full.jpg"
      },
      "coordinates": {
        "latitude": 30.343798,
        "longitude": -97.87032
      }
    },
    {
      "zpid": "29502820",
      "url": "https://www.trulia.com/home/7504-elm-forest-rd-austin-tx-78745-29502820",
      "title": "7504 Elm Forest Rd, Austin, TX 78745",
      "address": {
        "street_address": "7504 Elm Forest Rd",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78745",
        "full_address": "7504 Elm Forest Rd, Austin, TX 78745"
      },
      "price": "$497,200",
      "price_value": 497200,
      "currency": "USD",
      "price_per_square_foot": "$299/sqft",
      "property_type": "SINGLE_FAMILY_HOME",
      "bedrooms": 3,
      "bathrooms": 1,
      "square_footage": "1,658 sqft",
      "lot_size": "0.44 acres",
      "tags": [
        "NEW - 21 HRS AGO",
        "AUCTION",
        "0.44 ACRES"
      ],
      "primary_photo": {
        "small": "https://www.trulia.com/pictures/thumbs_3/zillowstatic/fp/9ac6d50f5cc77dd74bea58a3edb69b1e-full.jpg",
        "medium": "https://www.trulia.com/pictures/thumbs_4/zillowstatic/fp/9ac6d50f5cc77dd74bea58a3edb69b1e-full.jpg",
        "__typename": "MEDIA_ImageResource",
        "large": "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/9ac6d50f5cc77dd74bea58a3edb69b1e-full.jpg"
      },
      "coordinates": {
        "latitude": 30.19203,
        "longitude": -97.80084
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
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "url": "https://www.trulia.com/home/2016-dinsdale-ln-austin-tx-78741-145654947",
  "title": "2016 Dinsdale Ln, Austin, TX 78741 | MLS# 3500356 | Trulia",
  "description": "2016 Dinsdale Ln, Austin, TX 78741 is a 1,704 sqft, 2 bed, 2 bath Condo listed for $389,000. Modern 2-story detached condo in the gated Edgewick community just minutes from Downtown Austin, Lady Bird Lake, and South Congress!...",
  "primary_photo": "https://www.trulia.com/pictures/thumbs_6/zillowstatic/fp/fc1c6fd07f2d7444b78c9ff0026a96fb-full.jpg",
  "zpid": "145654947",
  "price": 389000,
  "zestimate": 381600,
  "rent_zestimate": 2457,
  "bedrooms": 2,
  "bathrooms": 2,
  "living_area_sqft": 1704,
  "year_built": 2016,
  "home_type": "CONDO",
  "home_status": "FOR_SALE",
  "days_on_zillow": 0,
  "address": {
    "street": "2016 Dinsdale Ln",
    "city": "Austin",
    "state": "TX",
    "zipcode": "78741"
  },
  "latitude": 30.22595977783203,
  "longitude": -97.73858642578125,
  "photos": [
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/fc1c6fd07f2d7444b78c9ff0026a96fb-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/f4f9da9edc64ae66d4b2b7243c6ddb5e-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/0b9914d0405b6d4697bf183b67cf18e0-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/e426b4e0547f3128ce67d3e9399be3a4-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/8b68a3a147c688c1c39f7f4384b4bbbb-full.jpg"
  ],
  "price_history": [
    {
      "__typename": "HOME_PriceHistoryChangeEvent",
      "date": "2025-07-11T00:00:00+00:00",
      "formattedDate": "Jul 11, 2025",
      "event": "PriceChange",
      "source": "Zillow Rentals",
      "mlsLogo": null,
      "price": {
        "price": 2800,
        "formattedPrice": "$2,800",
        "formattedPriceAbb": "$2.8K",
        "__typename": "HOME_SinglePrice"
      },
      "priceChange": {
        "priceChangeValue": {
          "formattedPrice": "$100",
          "__typename": "HOME_SinglePrice"
        },
        "priceChangePercent": -0.034482758620689655,
        "formattedPriceChangePercent": "3%",
        "priceChangeDirection": "DOWN",
        "__typename": "HOME_PriceChange"
      },
      "attributes": []
    },
    {
      "__typename": "HOME_PriceHistoryChangeEvent",
      "date": "2025-06-05T00:00:00+00:00",
      "formattedDate": "Jun 5, 2025",
      "event": "PriceChange",
      "source": "Unlock MLS #6135270",
      "mlsLogo": null,
      "price": {
        "price": 399999,
        "formattedPrice": "$399,999",
        "formattedPriceAbb": "$400K",
        "__typename": "HOME_SinglePrice"
      },
      "priceChange": {
        "priceChangeValue": {
          "formattedPrice": "$20,001",
          "__typename": "HOME_SinglePrice"
        },
        "priceChangePercent": -0.04762142857142857,
        "formattedPriceChangePercent": "5%",
        "priceChangeDirection": "DOWN",
        "__typename": "HOME_PriceChange"
      },
      "attributes": []
    },
    {
      "__typename": "HOME_PriceHistoryChangeEvent",
      "date": "2025-01-18T00:00:00+00:00",
      "formattedDate": "Jan 18, 2025",
      "event": "PriceChange",
      "source": "Unlock MLS #6135270",
      "mlsLogo": null,
      "price": {
        "price": 399999,
        "formattedPrice": "$399,999",
        "formattedPriceAbb": "$400K",
        "__typename": "HOME_SinglePrice"
      },
      "priceChange": {
        "priceChangeValue": {
          "formattedPrice": "$30,001",
          "__typename": "HOME_SinglePrice"
        },
        "priceChangePercent": -0.06976976744186046,
        "formattedPriceChangePercent": "7%",
        "priceChangeDirection": "DOWN",
        "__typename": "HOME_PriceChange"
      },
      "attributes": []
    }
  ],
  "tax_history": [
    {
      "year": 2025,
      "taxValue": {
        "formattedPrice": "$6,961",
        "__typename": "HOME_SinglePrice"
      },
      "totalAssessment": {
        "formattedPrice": "$340,124",
        "__typename": "HOME_SinglePrice"
      },
      "taxChangeValue": null,
      "changeValue": null,
      "__typename": "HOME_Assessments"
    }
  ],
  "schools_and_neighborhood": {
    "neighborhood": "Parker Lane",
    "assigned_schools": [
      {
        "level": "Middle",
        "name": "Fulmore Middle School",
        "grades": "",
        "distance_miles": "19.2 miles",
        "greatschools_rating": 4
      },
      {
        "level": "Elementary",
        "name": "Linder Elementary School",
        "grades": "",
        "distance_miles": "0.1 miles",
        "greatschools_rating": 2
      }
    ],
    "shopping_centers": [
      {
        "name": "Shopping center (Austin)",
        "distance": "10.7 miles",
        "drive_time": "24 min drive"
      },
      {
        "name": "Twin Oaks Shopping Center (Austin)",
        "distance": "1.2 miles",
        "drive_time": "3 min drive"
      }
    ],
    "walk_score": null,
    "transit_score": null,
    "bike_score": null,
    "flood_hazard_score": null
  },
  "schools": [
    {
      "level": "Middle",
      "name": "Fulmore Middle School",
      "grades": "",
      "distance_miles": "19.2 miles",
      "greatschools_rating": 4
    },
    {
      "level": "Elementary",
      "name": "Linder Elementary School",
      "grades": "",
      "distance_miles": "0.1 miles",
      "greatschools_rating": 2
    },
    {
      "level": "High",
      "name": "Travis High School",
      "grades": "",
      "distance_miles": "15.5 miles",
      "greatschools_rating": 1
    }
  ],
  "neighborhood": "Parker Lane",
  "shopping_centers": [
    {
      "name": "Shopping center (Austin)",
      "distance": "10.7 miles",
      "drive_time": "24 min drive"
    },
    {
      "name": "Twin Oaks Shopping Center (Austin)",
      "distance": "1.2 miles",
      "drive_time": "3 min drive"
    },
    {
      "name": "Brodie Oaks Shopping Center (Austin)",
      "distance": "3.4 miles",
      "drive_time": "7 min drive"
    }
  ],
  "hoa_fee": "$400/Monthly",
  "lot_size": "1,176 sq ft",
  "heating": [
    "Central",
    "Natural Gas"
  ],
  "cooling": [
    "Central Air"
  ],
  "parking": [
    "Garage spaces: 1",
    "Covered spaces: 1",
    "Parking spaces: 1",
    "Assigned"
  ],
  "agent": {
    "name": "Nicholas Bludau",
    "phone": "+1 555-0100",
    "email": "",
    "broker_name": "Austin Marketing + Development",
    "broker_phone": "+1 555-0100",
    "mls_id": "3500356",
    "mls_name": "Unlock MLS"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
