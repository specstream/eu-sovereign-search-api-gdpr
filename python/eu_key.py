"""Set an API key to search only from SpecStream's servers in Frankfurt and to keep no request text or answer.

    export SPECSTREAM_MANAGE_TOKEN=...   # the account owner's session token or a management key
    python python/eu_key.py create "eu production"     # a new key with both settings on
    python python/eu_key.py set <key id>               # turn both on for a key you already have
    python python/eu_key.py list                       # each key with its two settings

eu_egress_only: every search with this key, on /v1/web-search and on every drop-in route, leaves from Frankfurt,
Germany, and reaches each search engine and page directly from there.
zero_retention: no request text and no answer is kept after the reply; the request log keeps only the time,
endpoint, key, status, latency and price.
"""
import json
import os
import sys

import requests

API = "https://api.specstream.ai"
EU = {"eu_egress_only": True, "zero_retention": True}


def _headers() -> dict:
    return {"Authorization": "Bearer " + os.environ["SPECSTREAM_MANAGE_TOKEN"]}


def create(name: str, spend_cap_cents: int = 10_000) -> dict:
    body = {"name": name, "scopes": ["finds:spend"], "spend_cap_cents": spend_cap_cents, **EU}
    r = requests.post(API + "/v1/account/keys", json=body, headers=_headers(), timeout=30)
    r.raise_for_status()
    return r.json()


def set_eu(key_id: str) -> dict:
    r = requests.patch(f"{API}/v1/account/keys/{key_id}", json=EU, headers=_headers(), timeout=30)
    r.raise_for_status()
    return r.json()


def list_keys() -> dict:
    r = requests.get(API + "/v1/account/keys", headers=_headers(), timeout=30)
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "list"
    if command == "create":
        made = create(sys.argv[2] if len(sys.argv) > 2 else "eu")
        print(json.dumps({k: v for k, v in made.items() if k != "token"}, indent=2))
        print("\nThe key, shown once. Put it in your secret manager:\n" + made["token"])
    elif command == "set":
        print(json.dumps(set_eu(sys.argv[2]), indent=2))
    else:
        print(json.dumps(list_keys(), indent=2))
