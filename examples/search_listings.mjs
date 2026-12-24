#!/usr/bin/env node
/**
 * Minimal zero-dependency Node.js (>= 18) client for Craigslist Real Estate Scraper on RapidAPI.
 * Usage: RAPIDAPI_KEY=your_key node examples/search_listings.mjs sfbay apa 5
 */

const apiKey = process.env.RAPIDAPI_KEY;
if (!apiKey) {
  console.error("Set RAPIDAPI_KEY from https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper");
  process.exit(1);
}

const city = process.argv[2] || "sfbay";
const category = process.argv[3] || "apa";
const maxListings = Math.min(10, Math.max(1, Number(process.argv[4] || 5)));

const res = await fetch("https://craigslist-real-estate-scraper.p.rapidapi.com/", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "x-rapidapi-host": "craigslist-real-estate-scraper.p.rapidapi.com",
    "x-rapidapi-key": apiKey,
  },
  body: JSON.stringify({
    mode: "search",
    city,
    category,
    maxListings,
    includePhotos: true,
    includeContactInfo: true,
    includeLeadScore: true,
  }),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}:`, await res.text());
  process.exit(1);
}

const rows = await res.json();
console.log(JSON.stringify(rows, null, 2));
