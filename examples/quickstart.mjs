// Quick tour of the CIVICUS Monitor JSON files.
// Run with Node 18+:  node quickstart.mjs

const BASE =
  "https://raw.githubusercontent.com/ChristianCrivelli/civicus-monitor-data/main/data/v1";

async function get(path) {
  const res = await fetch(`${BASE}/${path}`);
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.json();
}

const ratings = await get("global.json");
console.log(`${ratings.length} countries tracked`);

const counts = {};
for (const { rating } of ratings) counts[rating] = (counts[rating] ?? 0) + 1;
console.table(counts);

const closed = ratings
  .filter((r) => r.rating === "Closed")
  .map((r) => r.country_name)
  .sort();
console.log(`Closed civic space: ${closed.join(", ")}`);
