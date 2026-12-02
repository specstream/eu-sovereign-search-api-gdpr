"""Your records of processing: calls and spend by day, by key, or by end user, as JSON or CSV.

    export SPECSTREAM_API_KEY=...   # an account key with account:read
    python python/usage_by_user.py end_user
    python python/usage_by_user.py day --csv > usage.csv

Every Search API and Extract API call is in the request log (GET /v1/account/requests), charged or not; a zero
retention key's calls show only the time, endpoint, key, status, latency and price.
"""
import json
import os
import sys

import requests

API = "https://api.specstream.ai"

if __name__ == "__main__":
    group = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "end_user"
    params = {"group": group}
    if "--csv" in sys.argv:
        params["format"] = "csv"
    r = requests.get(API + "/v1/account/usage", params=params,
                     headers={"Authorization": "Bearer " + os.environ["SPECSTREAM_API_KEY"]}, timeout=30)
    r.raise_for_status()
    print(r.text if "--csv" in sys.argv else json.dumps(r.json(), indent=2))
