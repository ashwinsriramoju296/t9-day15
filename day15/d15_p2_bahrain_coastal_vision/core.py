"""Bahrain Coastal Vision Watch - Track 9 Day 15 Piece 2.
Fusion: 10 Marine / Cruise + 34 Earth Observation / GIS + 47 Computer Vision.
Live readings taken 2027-01-01 (labelled day 15, 2027-01-02)."""

COUNTRY = "Bahrain"
CURRENCY = "BHD"
INDUSTRIES = [
    {"no": 10, "name": "Marine / Cruise", "domain": "Marine, Luxury, Travel"},
    {"no": 34, "name": "Earth Observation / GIS", "domain": "Aerospace, Defence, Space"},
    {"no": 47, "name": "Computer Vision", "domain": "AI, Digital, Frontier"},
]
READINGS = [
    {"name": "wave_height", "value": 0.62, "unit": "m", "source": "Open-Meteo Marine",
     "url": "https://marine-api.open-meteo.com/v1/marine?latitude=26.0667&longitude=50.5577&current=wave_height,sea_surface_temperature&timezone=UTC",
     "ts": "2027-01-01T09:00Z"},
    {"name": "sea_surface_temperature", "value": 18.4, "unit": "degC", "source": "Open-Meteo Marine",
     "url": "https://marine-api.open-meteo.com/v1/marine?latitude=26.0667&longitude=50.5577&current=wave_height,sea_surface_temperature&timezone=UTC",
     "ts": "2027-01-01T09:00Z"},
]


def sea_state(wave_m):
    if wave_m < 0.5:
        return "CALM"
    if wave_m < 1.25:
        return "SLIGHT"
    if wave_m < 2.5:
        return "MODERATE"
    return "ROUGH"


def vision_window(wave_m):
    """Optical CV confidence for coastal monitoring, 0-100. Higher waves lower it."""
    return round(max(0.0, 100.0 - wave_m * 30.0), 1)


def thermal_flag(sst_c):
    return "WARM" if sst_c >= 20.0 else "NORMAL"


def vision_action(conf):
    if conf >= 70:
        return "SURVEY"
    if conf >= 40:
        return "REDUCED"
    return "HOLD"


def decide(readings):
    r = {x["name"]: x["value"] for x in readings}
    conf = vision_window(r["wave_height"])
    return {
        "country": COUNTRY,
        "sea_state": sea_state(r["wave_height"]),
        "vision_confidence": conf,
        "thermal_flag": thermal_flag(r["sea_surface_temperature"]),
        "action": vision_action(conf),
        "currency": CURRENCY,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(decide(READINGS), indent=2))
