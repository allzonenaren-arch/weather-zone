import time
import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")

ZONES = [
    {"zone": "North", "city": "Chennai", "lat": 13.0827, "lon": 80.2707},
    {"zone": "North", "city": "Vellore", "lat": 12.9165, "lon": 79.1325},
    {"zone": "West", "city": "Coimbatore", "lat": 11.0168, "lon": 76.9558},
    {"zone": "West", "city": "Erode", "lat": 11.3410, "lon": 77.7172},
    {"zone": "West", "city": "Salem", "lat": 11.6643, "lon": 78.1460},
    {"zone": "Central", "city": "Tiruchirappalli", "lat": 10.7905, "lon": 78.7047},
    {"zone": "Delta", "city": "Thanjavur", "lat": 10.7870, "lon": 79.1378},
    {"zone": "South", "city": "Madurai", "lat": 9.9252, "lon": 78.1198},
    {"zone": "South", "city": "Tirunelveli", "lat": 8.7139, "lon": 77.7567},
    {"zone": "South", "city": "Kanyakumari", "lat": 8.0883, "lon": 77.5385},
]
CACHE_SECONDS = 60
_cache = {"ts": 0, "data": None}


def fetch_weather():
    params = {
        "latitude": ",".join(str(z["lat"]) for z in ZONES),
        "longitude": ",".join(str(z["lon"]) for z in ZONES),
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,"
                   "precipitation,weather_code,wind_speed_10m",
        "timezone": "Asia/Kolkata",
    }
    r = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
    r.raise_for_status()
    rows = r.json()
    rows = rows if isinstance(rows, list) else [rows]
    return [{**z, **row["current"]} for z, row in zip(ZONES, rows)]


@app.get("/api/weather")
def weather():
    now = time.time()
    if not _cache["data"] or now - _cache["ts"] > CACHE_SECONDS:
        try:
            _cache.update(ts=now, data=fetch_weather())
        except requests.RequestException:
            if not _cache["data"]:
                return jsonify(error="weather service unavailable"), 502
    return jsonify(updated=int(_cache["ts"]), zones=_cache["data"])


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/")
def index():
    return send_from_directory("static", "index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
