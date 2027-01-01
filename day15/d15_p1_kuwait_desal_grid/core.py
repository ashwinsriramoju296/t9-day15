"""Kuwait Desalination & Grid Observability Watch - Track 9 Day 15 Piece 1.
Fusion: 58 Water / Desalination + 9 Energy Storage / Transmission + 46 Observability / Security.
Live readings taken 2027-01-01 (labelled day 15, 2027-01-02)."""

COUNTRY = "Kuwait"
CURRENCY = "KWD"
INDUSTRIES = [
    {"no": 58, "name": "Water / Desalination", "domain": "Bio, Medical, Water"},
    {"no": 9, "name": "Energy Storage / Transmission", "domain": "Energy & Extractives"},
    {"no": 46, "name": "Observability / Security", "domain": "AI, Digital, Frontier"},
]
READINGS = [
    {"name": "air_temp", "value": 16.9, "unit": "degC", "source": "Open-Meteo",
     "url": "https://api.open-meteo.com/v1/forecast?latitude=29.3759&longitude=47.9774&current=temperature_2m,wind_speed_10m&timezone=UTC",
     "ts": "2027-01-01T09:00Z"},
    {"name": "wind_speed", "value": 13.3, "unit": "km/h", "source": "Open-Meteo",
     "url": "https://api.open-meteo.com/v1/forecast?latitude=29.3759&longitude=47.9774&current=temperature_2m,wind_speed_10m&timezone=UTC",
     "ts": "2027-01-01T09:00Z"},
    {"name": "electricity_access", "value": 100.0, "unit": "%", "source": "World Bank EG.ELC.ACCS.ZS",
     "url": "https://api.worldbank.org/v2/country/KWT/indicator/EG.ELC.ACCS.ZS?format=json&date=2024",
     "ts": "2024 (fetched 2027-01-01)"},
]


def cooling_band(temp_c):
    if temp_c >= 40:
        return "EXTREME"
    if temp_c >= 28:
        return "HIGH"
    if temp_c >= 18:
        return "MODERATE"
    return "LOW"


def grid_stress(temp_c, wind_kmh):
    t = max(0.0, min(1.0, (temp_c - 10) / 35.0))
    w = max(0.0, min(1.0, wind_kmh / 60.0))
    return round(100 * (0.7 * t + 0.3 * (1 - w)), 1)


def desal_supply_risk(temp_c, wind_kmh, access_pct):
    stress = grid_stress(temp_c, wind_kmh)
    access_penalty = max(0.0, 100.0 - access_pct)
    return round(min(100.0, stress + access_penalty), 1)


def observability_action(risk):
    if risk >= 70:
        return "ALERT"
    if risk >= 40:
        return "WATCH"
    return "NORMAL"


def decide(readings):
    r = {x["name"]: x["value"] for x in readings}
    risk = desal_supply_risk(r["air_temp"], r["wind_speed"], r["electricity_access"])
    return {
        "country": COUNTRY,
        "risk_score": risk,
        "cooling_band": cooling_band(r["air_temp"]),
        "action": observability_action(risk),
        "currency": CURRENCY,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(decide(READINGS), indent=2))
