// Read the Trifecta Consumer Health Statistics feed and print the
// headline statistics.
//
// The feed collects 43 statistics on the U.S. household — debt,
// delinquency, income, saving, jobs, sentiment and credit conditions —
// each as published by its source agency. The feed is free to read
// and display with attribution — see the repository README for terms.
//
// Feed: https://trifectasignals.com/consumer-health-data.json
// Page: https://trifectasignals.com/consumer-health
//
// Run with Node 18+:  node consumer_health_data.mjs

const FEED_URL = "https://trifectasignals.com/consumer-health-data.json";

const HEADLINE_KEYS = [
  "total-debt",
  "overall-delinquency",
  "debt-service-ratio",
  "saving-rate",
  "unemployment",
  "sentiment",
  "mortgage-rate",
];

const res = await fetch(FEED_URL);
if (!res.ok) throw new Error(`Feed request failed: ${res.status}`);
const feed = await res.json();

const stats = new Map(feed.statistics.map((s) => [s.key, s]));
console.log(`${feed.feed} — generated ${feed.generatedAt}`);
console.log(`${stats.size} statistics. Headlines:`);
for (const key of HEADLINE_KEYS) {
  const s = stats.get(key);
  if (!s) continue;
  console.log(`  ${s.name}: ${s.valueFormatted} (${s.asOfLabel}, ${s.source})`);
}
