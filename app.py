"""Read-only Polymarket public market monitor; does not place trades."""
import sys
import requests

API_URL = "https://gamma-api.polymarket.com/markets"
LIMIT = 20
TIMEOUT_SECONDS = 15

def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0

def main():
    params = {
        "active": "true",
        "closed": "false",
        "limit": LIMIT,
        "order": "volume24hr",
        "ascending": "false",
    }
    try:
        response = requests.get(API_URL, params=params, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()
        markets = response.json()
        if not isinstance(markets, list):
            raise ValueError("Unexpected API response format")
    except (requests.RequestException, ValueError) as exc:
        print(f"Unable to fetch market data: {exc}", file=sys.stderr)
        return 1

    print(f"Active Polymarket markets by reported 24h volume (top {len(markets)}):")
    print("-" * 90)
    for i, market in enumerate(markets, 1):
        title = market.get("question") or market.get("title") or "Untitled market"
        volume = number(market.get("volume24hr"))
        slug = market.get("slug")
        print(f"{i:>2}. {title}")
        print(f"    Reported 24h volume: ${volume:,.2f}")
        if slug:
            print(f"    https://polymarket.com/market/{slug}")
    print("\nRead-only research tool; not a trading recommendation.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
