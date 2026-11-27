"""Trulia scraper API: DataGuru Python SDK example.

Runs DataGuru's Trulia APIs and prints the JSON they return:
  - Trulia Real Estate Agents: $0.0012 per successful request ($1.20 per 1,000)
  - Trulia Real Estate Search: $0.0012 per successful request ($1.20 per 1,000)
  - Trulia Property Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py trulia-agents
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def trulia_agents(dg):
    """Trulia Real Estate Agents: Directory of local real estate agents on Trulia with ratings and past sales."""
    return dg.call(
        "trulia-agents",
        target="Austin, TX",
    )


def trulia_search(dg):
    """Trulia Real Estate Search: Search homes for sale or rent on Trulia."""
    return dg.call(
        "trulia-search",
        query="Austin, TX",
    )


def trulia_property_details(dg):
    """Trulia Property Details. Finds a URL with Trulia Real Estate Search first (both calls are billed)."""
    results = trulia_search(dg)
    url = first_url(results, r"https://www\.trulia\.com/home/[\w%./?=&~-]+")
    return dg.call("trulia-property-details", target=url)


EXAMPLES = {
    "trulia-agents": trulia_agents,
    "trulia-search": trulia_search,
    "trulia-property-details": trulia_property_details,
}
DEFAULT = ['trulia-agents', 'trulia-search', 'trulia-property-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
