"""Lightweight Python client for the USGS Earthquake API."""

import requests
from datetime import datetime, timezone

BASE = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary"
QUERY = "https://earthquake.usgs.gov/fdsnws/event/1/query"

FEEDS = {
    "significant": "significant",
    "m45": "4.5",
    "m25": "2.5",
    "m1": "1.0",
    "all": "all",
}
PERIODS = {"hour": "hour", "day": "day", "week": "week", "month": "month"}


def _parse(features):
    results = []
    for f in features:
        p = f["properties"]
        coords = f["geometry"]["coordinates"]
        results.append({
            "id": f["id"],
            "mag": p.get("mag"),
            "place": p.get("place"),
            "time": datetime.fromtimestamp(p["time"] / 1000, tz=timezone.utc).isoformat(),
            "depth_km": coords[2] if len(coords) > 2 else None,
            "longitude": coords[0],
            "latitude": coords[1],
            "tsunami": p.get("tsunami", 0),
            "felt": p.get("felt"),
            "url": p.get("url"),
        })
    return results


class EarthquakeClient:
    def __init__(self, timeout=30):
        self.timeout = timeout

    def _feed(self, level, period):
        url = f"{BASE}/{level}_{period}.geojson"
        r = requests.get(url, timeout=self.timeout)
        r.raise_for_status()
        return _parse(r.json()["features"])

    def near(self, latitude, longitude, max_radius_km=100, min_magnitude=None):
        params = {
            "format": "geojson",
            "latitude": latitude,
            "longitude": longitude,
            "maxradiuskm": max_radius_km,
        }
        if min_magnitude:
            params["minmagnitude"] = min_magnitude
        r = requests.get(QUERY, params=params, timeout=self.timeout)
        r.raise_for_status()
        return _parse(r.json()["features"])

    def query(self, starttime=None, endtime=None, **params):
        params["format"] = "geojson"
        if starttime:
            params["starttime"] = starttime
        if endtime:
            params["endtime"] = endtime
        r = requests.get(QUERY, params=params, timeout=self.timeout)
        r.raise_for_status()
        return _parse(r.json()["features"])


def _make_feed_method(level, period):
    def method(self):
        return self._feed(level, period)
    method.__doc__ = f"Get {level} earthquakes for the past {period}."
    return method


for _level, _lval in FEEDS.items():
    for _period in PERIODS:
        setattr(EarthquakeClient, f"{_level}_{_period}", _make_feed_method(_lval, _period))


if __name__ == "__main__":
    client = EarthquakeClient()
    quakes = client.significant_month()
    print(f"Significant earthquakes (past 30 days): {len(quakes)}")
    for q in quakes[:5]:
        print(f"  M{q['mag']:.1f} — {q['place']}")
