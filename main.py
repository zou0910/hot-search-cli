#!/usr/bin/env python3
"""Fetch and print the current Weibo hot search list.

Usage:
    python3 main.py [count]

Uses only the Python standard library.
"""

import json
import sys
import urllib.request

API_URL = "https://weibo.com/ajax/side/hotSearch"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0 Safari/537.36",
    "Referer": "https://weibo.com/",
}


def fetch_hot_list():
    req = urllib.request.Request(API_URL, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data.get("data", {}).get("realtime", [])


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    items = fetch_hot_list()[:count]
    for i, item in enumerate(items, 1):
        word = item.get("word", "")
        heat = item.get("num", "")
        print(f"{i:>2}. {word}  ({heat})")


if __name__ == "__main__":
    main()
