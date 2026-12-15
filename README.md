# CIVICUS Monitor civic-space ratings as JSON

Every country's [CIVICUS Monitor](https://monitor.civicus.org) civic-space rating as clean, static JSON files: one file for all countries, one per country, a rating-change history and a JSON Schema. No server, no database, no API key, just files you can fetch with any HTTP client.

> **Note:** the files here are produced by a private pipeline I maintain, which re-reads the CIVICUS Monitor data page each month, normalises it and writes these files. This repository publishes the output. Check `data/v1/meta.json` to see when the data was last refreshed.

## Endpoints

Base URL: `https://raw.githubusercontent.com/ChristianCrivelli/civicus-monitor-data/main/data/v1/`

| File | What it contains |
|---|---|
| [`global.json`](data/v1/global.json) | All countries (about 200 records) |
| `countries/{ISO3}.json` | One country, e.g. [`countries/PRT.json`](data/v1/countries/PRT.json) |
| `history/{ISO3}.json` | Changelog of rating/score changes for one country |
| [`history/recent.json`](data/v1/history/recent.json) | The most recent changes across all countries, newest first |
| [`meta.json`](data/v1/meta.json) | Schema version, country count, last refresh, licence |
| [`schema.json`](data/v1/schema.json) | JSON Schema (draft 2020-12) for every file above |

For faster, edge-cached responses use jsDelivr's GitHub mirror with the same paths, for example
`https://cdn.jsdelivr.net/gh/ChristianCrivelli/civicus-monitor-data@main/data/v1/global.json`.

## Quickstart

```bash
curl https://raw.githubusercontent.com/ChristianCrivelli/civicus-monitor-data/main/data/v1/countries/PRT.json
```

```python
import requests

BASE = "https://raw.githubusercontent.com/ChristianCrivelli/civicus-monitor-data/main/data/v1"
ratings = requests.get(f"{BASE}/global.json", timeout=30).json()
print(f"{len(ratings)} countries tracked")
```

More complete examples (counting countries per rating, reading one country's history) are in [`examples/`](examples/).

## Record format

Each country record looks like this:

```json
{
  "country_code": "PRT",
  "country_name": "Portugal",
  "rating": "Open",
  "score": 92.1,
  "source_url": "https://monitor.civicus.org/country/portugal/",
  "last_updated": "2026-08-15T16:00:00+00:00"
}
```

`rating` is one of CIVICUS's five civic-space categories: `Closed`, `Repressed`, `Obstructed`, `Narrowed` or `Open`. `country_code` is the ISO 3166-1 alpha-3 code.

### Rating history

CIVICUS re-rates countries about once a year, so most refreshes change nothing. Instead of a full snapshot every month, each country has an append-only changelog that only grows when its rating or score actually moves. Each entry has `changed_at`, `rating`, `score`, `previous_rating`, `previous_score` and `source_url`. The first entry for a country has `previous_rating` and `previous_score` set to `null`: that is when tracking began, not a real change. A country without a history file simply hasn't changed since tracking began.

`history/recent.json` holds the last 50 changes across all countries, newest first, with a `country_code` on each entry. It is empty until the first rating change after tracking began.

## How the data is made

1. The pipeline reads the ratings that the CIVICUS Monitor embeds in its public [data page](https://monitor.civicus.org/data/).
2. It maps each country name to an ISO3 code, with a small manual list for names that don't resolve automatically.
3. It writes the files above and appends history entries only when a rating or score changes.
4. If the page structure changes, the pipeline stops with an error rather than publishing bad data.

## Licence and attribution

All civic-space ratings and research are produced by the **CIVICUS Monitor**, an initiative of [CIVICUS: World Alliance for Citizen Participation](https://www.civicus.org), and published under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This repository only reformats that data (normalised fields, ISO3 codes, a rating-history changelog). It is not affiliated with or endorsed by CIVICUS.

- **Data** (`data/`): CC BY-SA 4.0. Please credit "CIVICUS Monitor" when you reuse it.
- **Example code** (`examples/`): MIT.

Questions, ideas or a use case you'd like supported? Open an issue or reach me on [LinkedIn](https://www.linkedin.com/in/christian-crivelli-120391231/).
