"""Monaco Yacht Inventory Twin - Track 9 Day 15 Piece 3.
Fusion: 11 Yacht / Car-Yacht Dealing + 44 Spatial Digital Twins + 54 Growth / Revenue Analytics.
Live readings taken 2027-01-01 (labelled day 15, 2027-01-02)."""

COUNTRY = "Monaco"
CURRENCY = "EUR"
INDUSTRIES = [
    {"no": 11, "name": "Yacht / Car-Yacht Dealing", "domain": "Marine, Luxury, Travel"},
    {"no": 44, "name": "Spatial Digital Twins", "domain": "AI, Digital, Frontier"},
    {"no": 54, "name": "Growth / Revenue Analytics", "domain": "AI, Digital, Frontier"},
]
READINGS = [
    {"name": "air_temp", "value": 10.4, "unit": "degC", "source": "Open-Meteo",
     "url": "https://api.open-meteo.com/v1/forecast?latitude=43.7384&longitude=7.4246&current=temperature_2m,wind_speed_10m&timezone=UTC",
     "ts": "2027-01-01T09:00Z"},
    {"name": "wind_speed", "value": 16.6, "unit": "km/h", "source": "Open-Meteo",
     "url": "https://api.open-meteo.com/v1/forecast?latitude=43.7384&longitude=7.4246&current=temperature_2m,wind_speed_10m&timezone=UTC",
     "ts": "2027-01-01T09:00Z"},
    {"name": "eur_usd", "value": 1.0585, "unit": "USD per EUR", "source": "Frankfurter ECB",
     "url": "https://api.frankfurter.dev/v1/latest?base=EUR&symbols=USD",
     "ts": "2026-12-31 (fetched 2027-01-01)"},
]


def charter_window(temp_c, wind_kmh):
    if wind_kmh > 35:
        return "NO-GO"
    if wind_kmh > 20:
        return "MARGINAL"
    if 5 <= temp_c <= 30:
        return "GO"
    return "MARGINAL"


def twin_occupancy_index(temp_c, wind_kmh):
    t = max(0.0, min(1.0, (temp_c - 5) / 25.0))
    w = max(0.0, min(1.0, 1.0 - (wind_kmh - 5) / 35.0))
    return round(100 * (0.5 * t + 0.5 * w), 1)


def usd_price(eur_price, rate):
    return round(eur_price * rate, 2)


def revenue_forecast(bookings, eur_ticket, rate):
    eur = round(bookings * eur_ticket, 2)
    return {"eur": eur, "usd": usd_price(eur, rate)}


def decide(readings):
    r = {x["name"]: x["value"] for x in readings}
    return {
        "country": COUNTRY,
        "charter_window": charter_window(r["air_temp"], r["wind_speed"]),
        "twin_index": twin_occupancy_index(r["air_temp"], r["wind_speed"]),
        "sample_usd": usd_price(1000.0, r["eur_usd"]),
        "currency": CURRENCY,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(decide(READINGS), indent=2))
