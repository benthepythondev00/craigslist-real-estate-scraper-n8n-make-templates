#!/usr/bin/env python3
"""Minimal zero-dependency Python client for Craigslist Real Estate Scraper on RapidAPI.

Usage: RAPIDAPI_KEY=your_key python3 examples/search_listings.py sfbay apa 5
"""
import json
import os
import sys
import urllib.request

api_key = os.environ.get("RAPIDAPI_KEY", "")
if not api_key:
    sys.exit("Set RAPIDAPI_KEY from https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper")

city = sys.argv[1] if len(sys.argv) > 1 else "sfbay"
category = sys.argv[2] if len(sys.argv) > 2 else "apa"
max_listings = min(10, max(1, int(sys.argv[3]) if len(sys.argv) > 3 else 5))

payload = json.dumps({
    "mode": "search",
    "city": city,
    "category": category,
    "maxListings": max_listings,
    "includePhotos": True,
    "includeContactInfo": True,
    "includeLeadScore": True,
}).encode("utf-8")

req = urllib.request.Request(
    "https://craigslist-real-estate-scraper.p.rapidapi.com/",
    data=payload,
    method="POST",
    headers={
        "Content-Type": "application/json",
        "x-rapidapi-host": "craigslist-real-estate-scraper.p.rapidapi.com",
        "x-rapidapi-key": api_key,
    },
)
with urllib.request.urlopen(req, timeout=60) as resp:
    rows = json.loads(resp.read().decode("utf-8"))
print(json.dumps(rows, indent=2, ensure_ascii=False))
