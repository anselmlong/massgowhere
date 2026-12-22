"""Every parish record of myCatholicSG's schedule -> one JSON file, following Firestore's pages.

Usage: python3 scripts/fetch_mycatholic.py <collection url> <key> <out.json>
Firestore ends a page early when the response gets big, whatever pageSize says, so one request can miss parishes.
"""
import json
import sys
import urllib.parse
import urllib.request


def fetch_all(url, key, get=None):
    get = get or (lambda u: json.load(urllib.request.urlopen(u, timeout=60)))
    docs, token = [], None
    while True:
        q = {"pageSize": 100, "key": key, **({"pageToken": token} if token else {})}
        page = get(f"{url}?{urllib.parse.urlencode(q)}")
        docs += page.get("documents", [])
        token = page.get("nextPageToken")
        if not token:
            return {"documents": docs}


if __name__ == "__main__":
    url, key, out = sys.argv[1:]
    with open(out, "w") as f:
        json.dump(fetch_all(url, key), f)
