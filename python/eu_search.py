"""Search the live web with an EU egress key, labeled by your own end user and capped per user per month.

    export SPECSTREAM_API_KEY=...   # a key with eu_egress_only and zero_retention on (python/eu_key.py)
    python python/eu_search.py "Bundesnetzagentur Entscheidung Rechenzentren 2026" user-4711

X-End-User-Id labels the call with your user; SpecStream keeps only the label's SHA-256 hash, and usage can be
summed by it. X-End-User-Cap-Cents caps what that user spends in the current UTC month: a call past the cap gets
402 with details.reason "end_user_cap". Fast search costs $1 per 1,000 calls.
"""
import hashlib
import os
import sys

import requests

API = "https://api.specstream.ai"


def eu_search(query: str, end_user: str, cap_cents: int = 500, num: int = 10) -> dict:
    r = requests.get(
        API + "/v1/web-search",
        params={"q": query, "num": num, "speed": "fast", "compact": "true"},
        headers={
            "Authorization": "Bearer " + os.environ["SPECSTREAM_API_KEY"],
            "X-End-User-Id": end_user,
            "X-End-User-Cap-Cents": str(cap_cents),
        },
        timeout=30,
    )
    if r.status_code == 402 and r.json().get("error", {}).get("details", {}).get("reason") == "end_user_cap":
        raise RuntimeError(f"{end_user} reached this month's cap of {cap_cents} cents")
    r.raise_for_status()
    return r.json()["data"]


if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else "Bundesnetzagentur Entscheidung Rechenzentren 2026"
    user = sys.argv[2] if len(sys.argv) > 2 else "user-4711"
    data = eu_search(query, user)
    for source in data.get("sources", [])[:5]:
        print(f"{source.get('title')}\n  {source.get('url')}")
    print("\nusage rows for this user carry the hash", hashlib.sha256(user.encode()).hexdigest()[:16] + "...")
