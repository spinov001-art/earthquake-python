# earthquake-python 🌍

A lightweight Python client for the USGS Earthquake API. Get real-time seismic data worldwide with zero dependencies beyond `requests`.

## Features

- **Real-time earthquakes** — significant, 4.5+, 2.5+, 1.0+, or all
- **Flexible time ranges** — past hour, day, week, or month
- **Location filtering** — by radius from coordinates or bounding box
- **Event details** — magnitude, depth, location, tsunami warning, felt reports
- **No API key needed** — completely free, maintained by US government

## Installation

```bash
pip install requests
```

## Quick Start

```python
from earthquake import EarthquakeClient

client = EarthquakeClient()

# Get significant earthquakes in the last 30 days
quakes = client.significant_month()
for q in quakes:
    print(f"M{q['mag']:.1f} — {q['place']} ({q['time']})")

# Get all earthquakes M4.5+ in the last 24 hours
quakes = client.m45_day()
print(f"{len(quakes)} earthquakes M4.5+ today")

# Get earthquakes near Tokyo (within 500km)
quakes = client.near(latitude=35.6762, longitude=139.6503, max_radius_km=500)
for q in quakes:
    print(f"M{q['mag']:.1f} — {q['place']} — depth: {q['depth_km']:.1f}km")
```

## API Reference

### Feed Methods

| Method | Description |
|--------|-------------|
| `significant_hour()` | Significant earthquakes, past hour |
| `significant_day()` | Significant earthquakes, past 24 hours |
| `significant_week()` | Significant earthquakes, past 7 days |
| `significant_month()` | Significant earthquakes, past 30 days |
| `m45_hour/day/week/month()` | M4.5+ earthquakes |
| `m25_hour/day/week/month()` | M2.5+ earthquakes |
| `m1_hour/day/week/month()` | M1.0+ earthquakes |
| `all_hour/day/week/month()` | All earthquakes |

### Query Methods

| Method | Description |
|--------|-------------|
| `near(lat, lon, max_radius_km)` | Earthquakes near a location |
| `query(starttime, endtime, **params)` | Custom USGS query |

### Response Fields

Each earthquake returns:
- `mag` — magnitude
- `place` — human-readable location
- `time` — ISO timestamp
- `depth_km` — depth in kilometers
- `tsunami` — 1 if tsunami warning issued
- `felt` — number of "felt" reports
- `url` — USGS event page

## Use Cases

- **Alert systems** — monitor earthquakes near your city
- **Data analysis** — study seismic patterns over time
- **Dashboards** — real-time earthquake map
- **Education** — teach plate tectonics with live data
- **Insurance/Risk** — assess seismic activity in regions

## Data Source

All data from [USGS Earthquake Hazards Program](https://earthquake.usgs.gov/), a US government service providing real-time seismic data worldwide since 1990.

## Related Projects

- [spacex-python](https://github.com/spinov001-art/spacex-python) — SpaceX launch data
- [open-meteo-python](https://github.com/spinov001-art/open-meteo-python) — Weather data
- [coingecko-python](https://github.com/spinov001-art/coingecko-python) — Crypto prices
- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis) — 50+ free APIs

## License

MIT


---

## Need a Custom Tool Built?

I build **production-ready scrapers, APIs, and data tools** — 78+ deployed on Apify, 270+ open-source repos.

📧 **[spinov001@gmail.com](mailto:spinov001@gmail.com)** — **$250 flat rate, 48h delivery.** Describe your project, get a free estimate in 2 hours.

🔧 **[Browse 78+ ready-made tools on Apify →](https://apify.com/knotless_cadence)**

