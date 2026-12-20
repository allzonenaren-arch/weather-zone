import app as weather_app


def test_health():
    c = weather_app.app.test_client()
    assert c.get("/healthz").json == {"status": "ok"}


def test_weather_uses_cache(monkeypatch):
    calls = []
    def fake():
        calls.append(1)
        return [{"zone": "North", "city": "Vellore", "temperature_2m": 30}]
    monkeypatch.setattr(weather_app, "fetch_weather", fake)
    weather_app._cache.update(ts=0, data=None)
    c = weather_app.app.test_client()
    assert c.get("/api/weather").json["zones"][0]["city"] == "Vellore"
    c.get("/api/weather")
    assert len(calls) == 1
