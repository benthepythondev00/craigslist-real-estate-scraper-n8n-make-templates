#!/usr/bin/env bash
set -euo pipefail

: "${RAPIDAPI_KEY:?Set RAPIDAPI_KEY from https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper}"

curl --silent --show-error --request POST \
  --url "https://craigslist-real-estate-scraper.p.rapidapi.com/" \
  --header "Content-Type: application/json" \
  --header "x-rapidapi-host: craigslist-real-estate-scraper.p.rapidapi.com" \
  --header "x-rapidapi-key: ${RAPIDAPI_KEY}" \
  --data '{"mode":"search","city":"sfbay","category":"apa","minBedrooms":2,"minPrice":1800,"maxPrice":4500,"maxListings":5,"includePhotos":true,"includeContactInfo":true,"includeLeadScore":true}'
